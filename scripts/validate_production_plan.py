"""Structural fixture checks only: never certify a production document."""
import argparse
from collections import Counter
from copy import deepcopy
import re
import unicodedata
from jsonschema import Draft202012Validator, ValidationError
from build_production_plan import ROOT, OUTPUT, read, build, digest, object_digest

FIXTURE = "curriculum/fixtures/production/fixture.json"
def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def validate_plan(plan):
    require(plan == build(), "slot plan differs from deterministic ledger expansion")
    slots = plan["slots"]
    require(len(slots)==len({s["slot_id"] for s in slots})==1243, "slot uniqueness/count")
    require(sum(bool(s["reserved_routes"]) for s in slots)==12, "route allocation")
    require(all(s["status"]=="unfilled_design_only" for s in slots), "non-empty planning slot")
    for s in slots:
        if s["role"]=="contextual_reading":
            require(set(s["allowed_pathways"])=={"authentic_educational","authentic_general"}, "contextual pathway drift")
        if s["role"]=="controlled_application":
            require(s["blocking_dependency"]=="approved_controlled_world_truth_and_reveal_manifest", "controlled gate removed")

def validate_fixture(f, plan):
    require(f["status"]=="isolated_test_fixture_never_train", "fixture promoted")
    schemas={"world":"controlled_world","projection":"world_projection","generation_contract":"generation_contract","document":"production_document","review":"quality_review"}
    for key,name in schemas.items():
        schema=read(f"schemas/{name}.schema.json")
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(f[key])
        require(f[key]["artifact_scope"]=="planning_fixture", "fixture scope changed")
    w,p,c,d,q=[f[k] for k in schemas]
    slot=next((s for s in plan["slots"] if s["slot_id"]==d["slot_id"]),None)
    require(slot is not None,"unknown slot")
    require(all(d[k]==slot[k] for k in ["requirement_id","unit_id","unit_revision","grade","role","validation_profile"]), "document slot mismatch")
    require(d["ledger_sha256"]==c["ledger_sha256"]==plan["ledger_sha256"],"stale ledger")
    require(c["slot_id"]==d["slot_id"]==p["authorized_slot_id"], "contract/projection slot mismatch")
    require(c["brief_sha256"]==slot["brief_hash"] and c["reserved_routes"]==slot["reserved_routes"],"invalid contract")
    require(d["pathway"]==c["pathway"] and d["pathway"] in slot["allowed_pathways"],"disallowed pathway")
    require(c["role"]==slot["role"] and c["profile"]==slot["validation_profile"],"contract role/profile")
    require(d["provenance"]["contract_id"]==c["contract_id"],"contract link")
    require(w["channel"]==p["channel"]=="fixture","cross-channel projection")
    require(p["instance_id"]==w["instance_id"] and p["world_sha256"]==object_digest(w),"world revision mismatch")
    require(p["projection_id"]==d["world_projection_id"]==c["world_projection_id"],"reveal link")
    facts={fact["fact_id"]:fact for fact in w["facts"]}
    require(len(facts)==len(w["facts"]),"duplicate world fact")
    rules={rule["rule_id"]:rule for rule in w["rules"]}
    require(len(rules)==len(w["rules"]),"duplicate rule")
    require(all(r in rules for r in p["allowed_rule_ids"]) and p["rules"]==[rules[r] for r in p["allowed_rule_ids"]],"projection rules drift")
    require(all(i in facts and facts[i]["channel"]=="fixture" for i in p["allowed_fact_ids"]),"private/foreign fact revealed")
    require(p["facts"]==[facts[i] for i in p["allowed_fact_ids"]],"projection contains unapproved fact or changed value")
    require(all(set(facts[i]["dependency_fact_ids"])<=set(p["allowed_fact_ids"]) for i in p["allowed_fact_ids"]),"private derivation dependency")
    text=d["text"]
    require(unicodedata.normalize("NFC",text)==text and text.strip()==text and "\r" not in text and not any(unicodedata.category(ch)=="Cc" and ch not in "\n\t" for ch in text),"noncanonical text")
    require(d["text_sha256"]==digest(text.encode()),"content hash mismatch")
    def check_span(span):
        require(0<=span["start"]<span["end"]<=len(text),"invalid evidence span")
        return text[span["start"]:span["end"]]
    registry=read("curriculum/pilot/competency_registry.json")
    comps={c["id"]:c for c in registry["competencies"]}
    concepts={c["id"] for c in registry["concepts"]}
    groups={(r["target_id"],g["id"],route["id"]):set(route["all_of"]) for r in registry["requirements"] for g in r["groups"] for route in g["routes"]}
    require(set(d["required_prior_competency_ids"])<=set(comps),"unknown prior competency")
    require(set(d["required_prior_competency_ids"])<=set(c["allowed_prior_competencies"]),"unexpected prerequisite")
    require({(x["id"],x["revision"]) for x in c["competency_contract_refs"]}=={(i,comps[i]["revision"]) for i in slot["target_competency_ids"]},"contract competency mismatch")
    for exp in d["exposures"]:
        check_span(exp["span"])
        require(exp["subject_id"] in (concepts if exp["kind"]=="concept_mention" else comps),"unknown exposure")
    require(any(e["subject_id"] in slot["target_competency_ids"] and e["kind"]=="guided_application" for e in d["exposures"]),"target missing")
    for route in d["routes"]:
        check_span(route["span"])
        require(groups.get((route["target_id"],route["group_id"],route["route_id"]),{"unknown"})<=set(d["required_prior_competency_ids"]),"invalid route witness")
    require(all(any((r["group_id"],r["route_id"])==(x["group_id"],x["route_id"]) for r in d["routes"]) for x in slot["reserved_routes"]),"reserved route not demonstrated")
    for a in d["world_assertions"]:
        require(check_span(a["span"])==a["statement"],"assertion text mismatch")
        require(set(a["fact_ids"])<=set(p["allowed_fact_ids"]),"hidden assertion reference")
        require(a["derivation_ref"] is None or a["derivation_ref"] in p["allowed_rule_ids"],"unapproved derivation")
    # Independently parse the entire fixture's rendered problem, including solution.
    # This exact fixture grammar is deliberately not a general NLP correctness checker.
    m=re.fullmatch(r"In a fictional storehouse, (\d+) counters are divided equally among (\d+) trays, with none left over\. How many counters go in each tray\? Because (\d+) × (\d+) = (\d+), each tray receives (\d+) counters\.",text)
    require(m is not None,"unexpected rendered assertion/format")
    total,n,method_n,method_q,method_total,answer=map(int,m.groups())
    require((total,n)==(facts["f.total"]["value"],facts["f.trays"]["value"]) and 0<=total<=999 and n>0,"invalid givens")
    remaining=total; count=0
    while remaining>=n:
        remaining-=n; count+=1
    require(remaining==0 and (method_n,method_q,method_total,answer)==(n,count,total,count),"wrong answer/derivation")
    require(q["record_sha256"]==object_digest(d) and q["text_sha256"]==d["text_sha256"] and q["document_id"]==d["document_id"] and q["revision"]==d["revision"],"stale review")
    require(q["review_kind"]=="fixture_only" and q["decision"]=="fixture_pass" and q["reviewer_id"]!=q["author_id"],"invalid fixture decision or self review")
    policy=read("curriculum/production/qa_policy.json")
    checks={x["gate_id"]:x for x in q["checks"]}
    require(len(checks)==len(q["checks"]) and all(checks.get(g,{}).get("outcome")=="pass" for g in policy["hard_gates"]),"missing or failing gate")
    rubric=q["rubric"]; rule=policy["rubric"]
    require(sum(rubric.values())>=rule["minimum_total"] and all(rubric[x]==2 for x in rule["full_score_dimensions"]) and min(rubric.values())>=rule["minimum_other_score"],"rubric failure")
    require(policy["fixture_excluded_from_training"] and policy["production_authorized_cost_usd"]==0,"planning policy changed")
    require(not c["approved_source_item_ids"] and not d["provenance"]["source_parts"],"fixture incorrectly incorporates source")
    require(d["families"]["world_instance_ids"]==[w["instance_id"]],"world family link")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    plan=read(OUTPUT); f=read(FIXTURE)
    validate_plan(plan); validate_fixture(f,plan)
    print("PASS: deterministic 1,243 empty slots; 12 route reservations; isolated fixture integrity and exact rendered calculation")
    if args.self_test:
        def update_text(x,new):
            d=x["document"]; d["text"]=new; d["text_sha256"]=digest(new.encode())
            for a in d["world_assertions"]:
                s=a["span"]; a["statement"]=new[s["start"]:s["end"]]
            x["review"]["text_sha256"]=d["text_sha256"]; x["review"]["record_sha256"]=object_digest(d)
        tests=[
            ("private fact reveal",lambda x:x["projection"]["allowed_fact_ids"].append("f.hidden")),
            ("changed projected value",lambda x:x["projection"]["facts"][0].update(value=25)),
            ("wrong rendered answer despite rehash",lambda x:update_text(x,x["document"]["text"].replace("receives 4","receives 5"))),
            ("bad evidence span",lambda x:x["document"]["exposures"][0]["span"].update(end=10000)),
            ("stale review",lambda x:x["review"].update(record_sha256="0"*64)),
            ("self-review",lambda x:x["review"].update(reviewer_id=x["review"]["author_id"])),
            ("missing hard gate",lambda x:x["review"]["checks"].pop()),
            ("fixture promoted",lambda x:x["document"].update(artifact_scope="production")),
            ("disallowed pathway",lambda x:x["document"].update(pathway="authentic_general")),
            ("unapproved prerequisite",lambda x:x["document"]["required_prior_competency_ids"].append("competency.math.divide_whole")),
            ("unapproved world assertion",lambda x:x["document"]["world_assertions"][0]["fact_ids"].append("f.hidden")),
        ]
        for name,mutate in tests:
            copy=deepcopy(f); mutate(copy)
            try:validate_fixture(copy,plan)
            except (ValueError,KeyError,ValidationError) as exc:print("PASS: rejected",name,"—",exc)
            else:raise AssertionError("accepted invalid fixture: "+name)
        for name, mutate in [
            ("missing slot",lambda x:x["slots"].pop()),
            ("route reservation removed",lambda x:next(s for s in x["slots"] if s["reserved_routes"])["reserved_routes"].clear()),
            ("contextual substitution",lambda x:next(s for s in x["slots"] if s["role"]=="contextual_reading")["allowed_pathways"].append("original_authored"))
        ]:
            copy=deepcopy(plan); mutate(copy)
            try:validate_plan(copy)
            except ValueError:print("PASS: rejected",name)
            else:raise AssertionError("accepted invalid plan: "+name)
    print("No production document, rights determination, human review, or training run validated.")

if __name__=="__main__":
    main()
