"""Offline planning and synthetic regression checks, NOT a real contamination audit."""
import argparse
from collections import defaultdict,Counter
from copy import deepcopy
import re
from jsonschema import Draft202012Validator, ValidationError
from build_production_plan import read, digest, object_digest
from build_assessment_plan import OUT, POLICY, build
from build_assessment_fixture import FIXTURE

def require(ok,msg):
    if not ok:raise ValueError(msg)

def validate_plan(p):
    require(p==build(),"reservation drift")
    policy=read(POLICY)
    rs=p["reservations"]
    require(len(rs)==len({x["reservation_id"] for x in rs})==394,"reservation cardinality")
    require(p["summary"]["items_by_partition"]=={"development":776,"final":1552},"item demand")
    require(p["summary"]["family_reservations_by_partition"]=={"development":394,"final":394},"family demand")
    for part in ("development","final"):
        for kind in ("direct","near_transfer"):
            selected=[r for r in rs if r["partition"]==part and r["construct"]==kind]
            require(len(selected)==len({r["competency_id"] for r in selected})==78,"incomplete core stratum")
    for r in rs:
        require(r["status"]=="reservation_only_no_items","actual benchmark content in plan")
        require(r["planned_independent_families"]==2 and r["planned_items"]==2*r["items_per_family"],"family budget")
    require(len(set(policy["sentinel_competency_ids"]))==16 and p["summary"]["dense_sentinel_dev_items"]==128,"sentinel coverage")
    require(policy["actual_generation_authorized"] is False and policy["training_reads_eval"] is False and policy["tokenizer_reads_eval"] is False and policy["final_peeking"] is False,"unsafe policy")
    return p

def schema(name,value):
    s=read(f"schemas/{name}.schema.json")
    Draft202012Validator.check_schema(s)
    Draft202012Validator(s).validate(value)

def audit_simulated(m):
    schema("assessment_partition_manifest",m)
    require(m["artifact_scope"]=="planning_fixture" and m["status"]=="simulation_only" and m["audit_status"]=="fixture_only","fixture manifest promoted")
    nodes={n["record_id"]:n for n in m["records"]}
    require(len(nodes)==len(m["records"]),"duplicate record identity")
    require(all(n["artifact_scope"]=="planning_fixture" for n in nodes.values()),"real item in fixture")
    parent={k:k for k in nodes}
    def root(k):
        while parent[k]!=k:
            parent[k]=parent[parent[k]];k=parent[k]
        return k
    def union(a,b):
        parent[root(b)]=root(a)
    seen={}
    for k,n in nodes.items():
        keys=[("actual_family_id",n["actual_family_id"]),("canonical_digest",n["canonical_digest"]),("normalized_digest",n["normalized_digest"])]
        keys += [(kind,identity) for kind,ids in n["family_keys"].items() for identity in ids]
        for key in keys:
            if key in seen:union(k,seen[key])
            else:seen[key]=k
    for e in m["edges"]:
        require(e["left"] in nodes and e["right"] in nodes,"unknown edge endpoint")
        require(e["resolution"]!="unresolved","unresolved overlap flag")
        require(e["kind"]!="hard" or e["resolution"]=="hard_confirmed","unreviewed hard edge")
        if e["kind"]=="hard" or e["resolution"]=="hard_confirmed":union(e["left"],e["right"])
    groups=defaultdict(set)
    for k,n in nodes.items():groups[root(k)].add(n["partition"])
    # A fixture/quarantined or different live partition sharing a hard component is inadmissible.
    for owners in groups.values():
        require(len(owners)<=1,"hard family crosses partitions: "+",".join(sorted(owners)))
    return {k for k,n in nodes.items() if n["partition"]=="train"}

def score_fixture(response,key):
    # Fixture-only parser, not general semantic scoring.
    value=response.strip()
    if not re.fullmatch(r"[0-9]{1,8}",value):return 0
    return int(int(value)==key["expected_result"])

def validate_fixture(f,p):
    require(f["status"]=="isolated_test_fixture_never_train_or_assess","fixture promoted")
    item,key=f["item"],f["answer"]
    schema("assessment_item",item);schema("assessment_answer",key)
    for x in (item,key):
        require(x["artifact_scope"]=="planning_fixture" and x["partition"]=="fixture" and x["status"]=="fixture_only","fixture item/key promoted")
    reservation=next((r for r in p["reservations"] if r["reservation_id"]==item["reservation_id"]),None)
    require(reservation and item["plan_sha256"]==object_digest(p),"unknown or stale reservation")
    require(item["primary_competency"]=={"competency_id":reservation["competency_id"],"revision":reservation["competency_revision"]} and item["construct"]==reservation["construct"] and item["profile"]==reservation["profile"],"item scope drift")
    require(item["prompt_sha256"]==digest(item["prompt"].encode())==key["prompt_sha256"],"prompt/key digest mismatch")
    require(key["item_id"]==item["item_id"] and key["item_revision"]==item["revision"] and key["answer_id"]==item["answer_record_id"],"answer link")
    require(key["author_id"]!=key["verifier_id"],"self-verification")
    # Exact grammar catches extra key or hidden annotation, not general text safety.
    m=re.fullmatch(r"Engineering fixture\. Two baskets contain (\d+) and (\d+) toy tiles\. How many tiles in total\? Return a whole number\.",item["prompt"])
    require(m is not None,"unexpected prompt content / key leakage")
    a,b=map(int,m.groups());count=len([None for _ in range(a)]+[None for _ in range(b)])
    require(type(key["expected_result"]) is int and key["expected_result"]==count and key["answerability"]=="answerable","independent oracle disagreement")
    require(key["components"]==[{"component_id":"value","criterion":"Exact total count","mandatory":True,"weight":1}],"unsupported scorer rubric")
    for case in f["scorer_cases"]:
        require(score_fixture(case["response"],key)==case["expected"],"scorer regression")
    train=audit_simulated(f["simulated_manifest"])
    require(set(f["simulated_train_allowlist"])==train and len(f["simulated_train_allowlist"])==len(train),"simulated loader allows other partition")
    return True

def main():
    a=argparse.ArgumentParser();a.add_argument("--self-test",action="store_true");args=a.parse_args()
    p=validate_plan(read(OUT));f=read(FIXTURE);validate_fixture(f,p)
    print("PASS: 78 competency reservations; 2,328 planned items, 788 family reservations; isolated scorer/partition fixture")
    if args.self_test:
        def n(x,index):return x["simulated_manifest"]["records"][index]
        def edge(x,left,right,kind,resolution):
            x["simulated_manifest"]["edges"].append({"left":left,"right":right,"relationship":"injected test","kind":kind,"resolution":resolution,"evidence_ref":"fixture.injected"})
        def prompt_leak(x):
            x["item"]["prompt"]+=" Answer: 5";h=digest(x["item"]["prompt"].encode());x["item"]["prompt_sha256"]=h;x["answer"]["prompt_sha256"]=h
        tests=[
          ("fixture promoted",lambda x:x["item"].update(partition="development")),
          ("stale prompt hash",lambda x:x["item"].update(prompt=x["item"]["prompt"]+"!")),
          ("answer leak even rehashed",prompt_leak),
          ("wrong answer key",lambda x:x["answer"].update(expected_result=6)),
          ("wrong answer revision",lambda x:x["answer"].update(item_revision=2)),
          ("self-verification",lambda x:x["answer"].update(verifier_id=x["answer"]["author_id"])),
          ("exact duplicate",lambda x:n(x,3).update(canonical_digest=n(x,0)["canonical_digest"])),
          ("normalized duplicate",lambda x:n(x,2).update(normalized_digest=n(x,1)["normalized_digest"])),
          ("shared actual family",lambda x:n(x,3).update(actual_family_id=n(x,0)["actual_family_id"])),
          ("shared original work",lambda x:n(x,3)["family_keys"].update(original_work_ids=n(x,0)["family_keys"]["original_work_ids"])),
          ("shared concrete template",lambda x:n(x,2)["family_keys"].update(template_family_ids=n(x,1)["family_keys"]["template_family_ids"])),
          ("shared world instance dev/final",lambda x:n(x,3)["family_keys"].update(world_instance_ids=n(x,2)["family_keys"]["world_instance_ids"])),
          ("hard paraphrase/containment adjudication",lambda x:edge(x,"sim.train.a","sim.final.a","hard","hard_confirmed")),
          ("transitive bridge",lambda x:edge(x,"sim.train.b","sim.dev.a","hard","hard_confirmed")),
          ("unresolved soft flag",lambda x:edge(x,"sim.train.a","sim.final.a","soft","unresolved")),
          ("fixture leakage by lineage",lambda x:n(x,0)["family_keys"].update(template_family_ids=n(x,4)["family_keys"]["template_family_ids"])),
          ("final loaded as train",lambda x:x["simulated_train_allowlist"].append("sim.final.a")),
          ("scorer regression case altered",lambda x:x["scorer_cases"][0].update(expected=0)),
        ]
        for name,mutate in tests:
            y=deepcopy(f);mutate(y)
            try:validate_fixture(y,p)
            except (ValueError,ValidationError,KeyError) as e: print("PASS: rejected",name)
            else:raise AssertionError("accepted "+name)
        for name,mutate in [("missing reservation",lambda x:x["reservations"].pop()),("partition drift",lambda x:x["reservations"][0].update(partition="train")),("fabricated completion",lambda x:x["reservations"][0].update(status="validated"))]:
            y=deepcopy(p);mutate(y)
            try:validate_plan(y)
            except ValueError: print("PASS: rejected",name)
            else:raise AssertionError("accepted "+name)
    print("No real held-out items, true partition audit, human review or model score validated.")
if __name__=="__main__":main()
