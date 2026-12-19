"""Build public assessment reservations only; never generate actual items or keys."""
from collections import Counter
from build_production_plan import ROOT, read, digest, object_digest
import json

LEDGER="curriculum/pilot/instructional_unit_plan.json"
REGISTRY="curriculum/pilot/competency_registry.json"
POLICY="curriculum/assessment/assessment_policy.json"
OUT="curriculum/assessment/assessment_reservation_plan.json"

def build():
    ledger,reg,policy=read(LEDGER),read(REGISTRY),read(POLICY)
    comps={c["id"]:c for c in reg["competencies"]}
    plans={a["competency_id"]:a for a in ledger["assessment_family_plans"]}
    integrations={i for u in ledger["units"] for r in u["requirements"] if r["role"]=="integration" for i in r["target_competency_ids"]}
    routes={}
    for u in ledger["units"]:
        for r in u["requirements"]:
            for route in r["required_route_examples"]:
                i=r["target_competency_ids"][0]
                routes.setdefault(i,[]).append((route["group_id"],route["route_id"]))
    reservations=[]
    for cid,c in sorted(comps.items()):
        a=plans[cid]
        specs=[("direct","Unseen in-scope instances using independent family mechanisms.",None),
               ("near_transfer","Same contract, independently authored representation/context shift; no added demand.",None)]
        if cid in integrations:
            specs.append(("composition","Novel joint use of constituents; evaluate each and combined constraints.",None))
        if cid in policy["far_transfer_anchors"]:
            specs.append(("far_transfer",policy["far_transfer_anchors"][cid],None))
        if cid in policy["calibration_anchors"]:
            specs.append(("calibration",policy["calibration_anchors"][cid],None))
        for group,route in sorted(routes.get(cid,[])):
            specs.append(("route_diagnostic","Explicit method request; assess result and separate method evidence.",{"group_id":group,"route_id":route}))
        for kind,brief,route in specs:
            suffix=kind if not route else f"{kind}.{route['group_id']}.{route['route_id']}"
            for partition in ["development","final"]:
                item_count=(2 if partition=="development" else 4) if route else (4 if partition=="development" else 8)
                # Reservations have public IDs, not private family keys.
                reservations.append({"reservation_id":f"reserve.{cid}.{suffix}.{partition}",
                    "assessment_plan_id":a["id"],"competency_id":cid,"competency_revision":c["revision"],
                    "unit_id":a["unit_id"],"grade":c["introduction_grade"],"profile":a["mode"],
                    "construct":kind,"partition":partition,"planned_independent_families":2,
                    "planned_items":item_count,"items_per_family":item_count//2,
                    "base_family_design":a["family_design"],"design_brief":brief,
                    "contract_sha256":object_digest(c),"route":route,
                    "status":"reservation_only_no_items"})
    totals=Counter(); counts=Counter(); by_kind={}
    for r in reservations:
        totals[r["partition"]]+=r["planned_items"]
        counts[r["partition"]]+=r["planned_independent_families"]
        by_kind.setdefault(r["construct"],Counter())[r["partition"]]+=r["planned_items"]
    return {"version":"0.7.0-draft","status":"public_reservations_only",
      "ledger_sha256":digest((ROOT/LEDGER).read_bytes()),"registry_sha256":digest((ROOT/REGISTRY).read_bytes()),
      "policy_sha256":digest((ROOT/POLICY).read_bytes()),"summary":{"competencies":len(comps),
      "strata_partition_reservations":len(reservations),"items_by_partition":dict(totals),
      "family_reservations_by_partition":dict(counts),"items_by_construct_partition":{k:dict(v) for k,v in by_kind.items()},
      "dense_sentinel_dev_items":len(policy["sentinel_competency_ids"])*8},
      "reservations":reservations}

if __name__=="__main__":
    result=build()
    (ROOT/OUT).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print(result["summary"])
