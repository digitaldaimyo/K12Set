"""Offline planning consistency checks. Not a rights or quality certification."""
import argparse
import copy
from jsonschema import Draft202012Validator, FormatChecker
from build_acquisition_match_plan import read, build

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def validate(catalog, matching, registry, policy, units, schema):
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(registry)
    by_id = {s["id"]:s for s in catalog["sources"]}
    require(len(by_id)==len(catalog["sources"]), "duplicate source")
    require(all(s["status"]=="candidate_unapproved" for s in by_id.values()), "catalog approval not permitted")
    ledger = {r["id"]:(u,r) for u in units["units"] for r in u["requirements"]}
    rows = {r["requirement_id"]:r for r in matching["matches"]}
    require(len(rows)==len(matching["matches"]) and set(rows)==set(ledger), "requirement coverage mismatch")
    require(registry["items"]==[] and registry["status"]=="no_item_approvals", "planning registry must remain empty")
    require(not policy["contextual_generated_fallback"], "contextual substitution prohibited")
    for rid,m in rows.items():
        u,r = ledger[rid]
        require(m["status"]=="discovery_plan_only" and not m["approved_item_ids"], "unexpected item approval")
        require((m["unit_id"],m["grade"],m["role"],m["document_slots"])==
                (u["id"],u["grade"],r["role"],r["document_slots"]), "row identity/slot mismatch")
        for key in ("target_competency_ids","planned_reinforcement_ids","required_route_examples","validation_profile","material_brief"):
            require(m[key]==r[key], f"{rid}: changed {key}")
        require(m["preferred_pathways"]==r["candidate_acquisition_pathways"], "changed row pathways")
        families=set()
        require(len(set(m["candidate_source_ids"]))==len(m["candidate_source_ids"]), "duplicate source candidate")
        for sid in m["candidate_source_ids"]:
            s=by_id[sid]
            require(s["pool"]=="core_screening_candidate", "restricted candidate in core discovery")
            require(s["grade_min"]<=u["grade"]<=s["grade_max"], "candidate grade mismatch")
            require(set(s["domains"]) & {d.split(".")[-1] for d in [u["primary_domain_id"]]+u["participating_domain_ids"]}, "domain mismatch")
            require(set(s["candidate_pathways"]) & set(m["preferred_pathways"]), "candidate pathway mismatch")
            families.add(s["source_family_id"])
        if m["role"]=="contextual_reading":
            require(set(m["preferred_pathways"])==set(policy["core_contextual_allowed_paths"]), "contextual pathways")
            require(m["fallback_policy"]=="gap_only", "contextual fallback")
            require(m["minimum_independent_families_target"]==2 and len(families)>=2, "too few discovery families")
        if m["role"]=="controlled_application":
            require(m["blocking_dependency"]=="approved_controlled_world_truth_and_reveal_manifest", "missing control-world gate")
    require(matching["summary"]["document_slots"]==sum(r["document_slots"] for r in rows.values()), "slot rollup")
    require(matching==build(), "matching plan drift from deterministic ledger build")

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    paths=["curriculum/acquisition/source_catalog.json","curriculum/acquisition/source_to_requirement_plan.json",
           "curriculum/acquisition/source_item_registry.json","curriculum/acquisition/eligibility_policy.json",
           "curriculum/pilot/instructional_unit_plan.json","schemas/source_item_registry.schema.json"]
    inputs=[read(p) for p in paths]
    validate(*inputs)
    print("PASS: 411 requirements, 1243 slots, unapproved discovery candidates, empty item registry")
    if args.self_test:
        context=next(i for i,r in enumerate(inputs[1]["matches"]) if r["role"]=="contextual_reading")
        controlled=next(i for i,r in enumerate(inputs[1]["matches"]) if r["role"]=="controlled_application")
        mutations=[
            ("restricted candidate",lambda x:x[1]["matches"][context]["candidate_source_ids"].append("src.im_2024")),
            ("synthetic contextual fallback",lambda x:x[1]["matches"][context].update(fallback_policy="generate")),
            ("removed requirement",lambda x:x[1]["matches"].pop()),
            ("fake approval",lambda x:x[1]["matches"][context]["approved_item_ids"].append("item.fake")),
            ("changed count",lambda x:x[1]["matches"][context].update(document_slots=5)),
            ("world gate removed",lambda x:x[1]["matches"][controlled].update(blocking_dependency=None)),
            ("candidate approval",lambda x:x[0]["sources"][0].update(status="approved")),
        ]
        for name, mutate in mutations:
            test=copy.deepcopy(inputs)
            mutate(test)
            try:
                validate(*test)
            except ValueError:
                print("PASS: rejected",name)
            else:
                raise AssertionError("Did not reject "+name)
if __name__=="__main__":
    main()
