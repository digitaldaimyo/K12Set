"""Validate planning data, not pedagogy or realized training. Run from any directory.

Requires Python 3.10+ and jsonschema. --self-test injects selected negative fixtures.
"""
import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import json
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def index(records, key="id"):
    result = {r[key]: r for r in records}
    require(len(result) == len(records), f"Duplicate {key}")
    return result


def check_budget(b):
    require(0 < b["min"] <= b["target"] <= b["max"], "Invalid budget ordering")


def check_registry(g, seed):
    jsonschema.validate(g, load("schemas/pilot_competency_registry.schema.json"))
    domains, families, concepts, c = [index(g[k]) for k in
                                      ("domains", "families", "concepts", "competencies")]
    require(set(x["domain_id"] for x in families.values()) <= domains.keys(), "Invalid family domain")
    require(set(x["domain_id"] for x in concepts.values()) <= domains.keys(), "Invalid concept domain")
    require({x["introduction_grade"] for x in c.values()} == set(range(13)), "Missing grade")
    for x in c.values():
        require(x["primary_family_id"] in families, "Invalid primary family")
        require(set(x["additional_domain_ids"]) <= domains.keys(), "Invalid additional domain")
        require(families[x["primary_family_id"]]["domain_id"] not in x["additional_domain_ids"], "Primary domain duplicated")
        require(set(x["concept_ids"]) <= concepts.keys(), "Invalid concept reference")
        require(x["status"] != "deprecated", "Deprecated competency selected")
    for x in seed["competencies"]:
        require(x["id"] in c, "Seed competency ID lost")
        y = c[x["id"]]
        require(y["revision"] >= x["revision"] and (x == y or y["revision"] > x["revision"]), "Unversioned seed competency change")
    reqs = index(g["requirements"], "target_id")
    require(reqs.keys() <= c.keys(), "Unknown requirement target")
    direct = {cid: set() for cid in c}
    for t, r in reqs.items():
        groups = index(r["groups"])
        for gr in groups.values():
            routes = index(gr["routes"])
            sets = [set(ro["all_of"]) for ro in routes.values()]
            for i, xs in enumerate(sets):
                require(t not in xs and xs <= c.keys(), "Invalid structural source/self-edge")
                require(not any(xs <= ys for j, ys in enumerate(sets) if i != j), "Duplicate/subsumed alternatives")
                for a in xs:
                    require(c[a]["introduction_grade"] <= c[t]["introduction_grade"], "Later-grade structural prerequisite")
                    direct[t].add(a)
    remaining = set(c)
    while remaining:
        ready = {t for t in remaining if not (direct[t] & remaining)}
        require(bool(ready), "Structural union graph cycle")
        remaining -= ready
    pairs = set()
    for s in g["supports"]:
        a, t = s["source_id"], s["target_id"]
        require(a in c and t in c and a != t and (a,t) not in pairs, "Invalid support edge")
        require(a not in direct[t], "Hard/soft duplicate")
        pairs.add((a,t))
    for group in index(g["co_introduction_groups"]).values():
        xs = set(group["competency_ids"])
        require(xs <= c.keys(), "Unknown co-introduction member")
        require(len({c[x]["introduction_grade"] for x in xs}) == 1, "Co-introduction grade mismatch")
        require(not any(direct[x] & xs for x in xs), "Co-introduction conflicts with structural prior exposure")
    return c, families, reqs, direct


def check_plan(g, plan, coverage, budget, blueprint, seed):
    c, families, reqs, direct = check_registry(g, seed)
    jsonschema.validate(plan, load("schemas/instructional_unit_plan.schema.json"))
    require("curriculum/pilot/competency_registry.json" == plan["registry_path"], "Registry path mismatch")
    scope = index(blueprint["cells"])
    units = index(plan["units"])
    aps = index(plan["assessment_family_plans"])
    aps_by = index(plan["assessment_family_plans"], "competency_id")
    require(aps_by.keys() == c.keys(), "Assessment-plan mapping incomplete")
    owns, steps, rows, later_review = {}, {}, {}, set()
    sums = defaultdict(lambda: Counter({"slots":0,"min":0,"target":0,"max":0}))
    grades = defaultdict(lambda: Counter({"units":0,"competencies":0,"slots":0,"min":0,"target":0,"max":0}))
    for uid, u in units.items():
        grade = u["grade"]; ids = set(u["introduced_competency_ids"]); reviews = set(u["planned_review_competency_ids"])
        require(ids <= c.keys() and reviews <= c.keys(), "Unknown taught/review competency")
        require(ids.isdisjoint(owns), "Duplicate primary introduction owner")
        require(all(c[x]["introduction_grade"] == grade and families[c[x]["primary_family_id"]]["domain_id"] == u["primary_domain_id"] for x in ids), "Grade/domain owner mismatch")
        expected_scope = f"scope.g{grade:02}.{u['primary_domain_id'].split('.')[-1]}"
        require(u["primary_scope_cell_id"] == expected_scope and expected_scope in scope, "Scope mismatch")
        extras = set().union(*(set(c[x]["additional_domain_ids"]) for x in ids)) - {u["primary_domain_id"]}
        require(set(u["participating_domain_ids"]) == extras, "Participating domain mismatch")
        require(set(u["concept_ids"]) == set().union(*(set(c[x]["concept_ids"]) for x in ids)), "Concept map mismatch")
        require(all(c[x]["introduction_grade"] < grade for x in reviews), "Review is not later than introduction")
        owns.update({x:uid for x in ids});later_review.update(reviews)
        require(set(u["assessment_plan_ids"]) == {aps_by[x]["id"] for x in ids}, "Unit assessment-plan mismatch")
        require(all(aps_by[x]["unit_id"] == uid for x in ids), "Assessment plan owner mismatch")
        role_targets = defaultdict(set);review_rows=set();tot=Counter({"slots":0,"min":0,"target":0,"max":0})
        direct_by={}
        for r in u["requirements"]:
            rid=r["id"];role=r["role"];targets=set(r["target_competency_ids"]);rt=set(r["planned_reinforcement_ids"])
            require(rid.startswith(uid+".req.") and rid not in rows, "Duplicate or incorrectly namespaced requirement row")
            rows[rid]=r
            require(targets<=ids and rt<=reviews, "Requirement references outside unit")
            if role in ("direct_instruction","worked_application","controlled_application","integration"):
                require(len(targets)==1 and not rt, "Targeted requirements must have one primary competency")
                cid=next(iter(targets))
                require(cid not in role_targets[role], "Duplicate targeted role row")
                role_targets[role].add(cid)
                if role=="direct_instruction":direct_by[cid]=rid
                if role=="integration":require(c[cid]["type"]=="compositional","Integration for noncompositional competency")
                expected={(group["id"],route["id"]) for group in reqs.get(cid,{}).get("groups",[]) if len(group["routes"])>1 for route in group["routes"]}
                listed={(k["group_id"],k["route_id"]) for k in r["required_route_examples"]}
                if role=="worked_application":
                    require(expected==listed and len(listed)==len(r["required_route_examples"]), "Alternate route coverage missing/duplicated")
                    needed=Counter()
                    for k in r["required_route_examples"]:needed[k["group_id"]]+=k["min_slots"]
                    require(all(n<=r["document_slots"] for n in needed.values()), "Insufficient route-specific slots")
                else:require(not listed,"Route examples only belong on worked rows")
            elif role=="reinforcement":
                require(not targets and len(rt)==1 and not r["required_route_examples"], "Invalid review row")
                require(review_rows.isdisjoint(rt), "Duplicate review row")
                review_rows.update(rt)
            elif role=="contextual_reading":
                require(not targets and not rt and not r["required_route_examples"], "Authentic reading does not imply target exposure")
                require(set(r["candidate_acquisition_pathways"])<= {"authentic_educational","authentic_general"}, "Authentic material silently replaced")
            count=r["document_slots"];check_budget(r["estimated_tokens_per_slot"])
            v=Counter({"slots":count,**{k:count*n for k,n in r["estimated_tokens_per_slot"].items()}})
            tot.update(v);sums[role].update(v)
        for role in ("direct_instruction","worked_application","controlled_application"):
            require(role_targets[role]==ids, "Missing target role: "+role)
        require(role_targets["integration"]=={x for x in ids if c[x]["type"]=="compositional"}, "Missing composition requirement")
        require(review_rows==reviews, "Review ledger mismatch")
        require(sum(r["document_slots"] for r in u["requirements"] if r["role"]=="contextual_reading")>=4,"Missing contextual reading slots")
        require(u["planned_document_slots"]==tot["slots"] and u["planned_tokens_estimate"]=={k:tot[k] for k in ("min","target","max")},"Unit budget disagreement")
        stepids=[]
        for step in u["introduction_steps"]:
            sid=step["step_id"];cid=step["competency_id"]
            require(cid in ids and step["required_direct_instruction_row_id"]==direct_by[cid], "Unresolved direct-introduction step")
            require(sid.startswith(uid+".step.") and cid not in steps,"Duplicate or invalid step")
            steps[cid]=(uid,sid);stepids.append(cid)
        require(stepids==u["introduced_competency_ids"] and set(stepids)==ids,"Step ordering/map mismatch")
        grades[grade].update(tot);grades[grade].update({"units":1,"competencies":len(ids)})
    require(owns.keys()==c.keys(), "Unowned target competency")
    require({x for x in c if c[x]["introduction_grade"]<12}<=later_review,"Missing later explicit review")
    seen=set();previous_grade=0
    for w in plan["introduction_order_witness"]:
        cid=w["competency_id"]
        require(cid in c and cid not in seen and steps[cid]==(w["unit_id"],w["step_id"]), "Invalid witness mapping")
        require(c[cid]["introduction_grade"]>=previous_grade and direct[cid]<=seen,"Witness fails grade order or prerequisite exposure")
        previous_grade=c[cid]["introduction_grade"];seen.add(cid)
    require(seen==c.keys(),"Witness does not cover inventory")
    cov=index(coverage["cells"],"scope_cell_id")
    require(cov.keys()==scope.keys(),"Coverage ledger incomplete")
    for sid,r in cov.items():
        base=scope[sid];p=[u for u in units.values() if u["primary_scope_cell_id"]==sid]
        secondary=[u["id"] for u in units.values() if u["grade"]==base["grade"] and base["domain_id"] in u["participating_domain_ids"]]
        require(set(r["primary_unit_ids"])=={u["id"] for u in p},"Coverage primary mismatch")
        require(set(r["primary_competency_ids"])=={x for u in p for x in u["introduced_competency_ids"]},"Coverage competency mismatch")
        require(set(r["secondary_unit_ids"])==set(secondary),"Coverage secondary mismatch")
        expected="selected_partial" if p else "cross_domain_application_only" if secondary else "deferred_from_bounded_pilot"
        require(r["status"]==expected,"Inflated or inconsistent scope status")
    total=Counter()
    for role,v in sums.items():total.update(v)
    require(budget["competencies"]==len(c) and budget["units"]==len(units) and budget["assessment_family_plans"]==len(aps) and budget["requirement_rows"]==len(rows),"Budget counts mismatch")
    require(budget["total"]==dict(total) and budget["by_role"]=={k:dict(v) for k,v in sums.items()},"Budget role rollup mismatch")
    require(budget["by_grade"]==[{"grade":i,**dict(grades[i])} for i in range(13)],"Budget grade rollup mismatch")
    require(budget["scope_status_counts"]==dict(Counter(x["status"] for x in cov.values())),"Scope status summary mismatch")
    return {"competencies":len(c),"units":len(units),"structural_links":sum(map(len,direct.values())),"support_links":len(g["supports"]),"independent_assessment_plans":len(aps),"explicit_later_review":len(later_review),**dict(total)}


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    g=load("curriculum/pilot/competency_registry.json");p=load("curriculum/pilot/instructional_unit_plan.json")
    cov=load("curriculum/pilot/scope_coverage.json");b=load("curriculum/pilot/material_budget_summary.json")
    bp=load("curriculum/blueprint/k12_scope_sequence.json");seed=load("curriculum/fixtures/water_resource_thread.graph.json")
    print(json.dumps(check_plan(g,p,cov,b,bp,seed),indent=2))
    trace=load("curriculum/pilot/competency_traceability.json")
    tc=index(trace["rows"],"competency_id")
    sc=index(bp["cells"])
    unit_owner={cid:u for u in p["units"] for cid in u["introduced_competency_ids"]}
    require(trace["scope_blueprint_version"]==bp["blueprint_version"] and tc.keys()==unit_owner.keys(),"Traceability registry mismatch")
    for cid,row in tc.items():
        u=unit_owner[cid]
        require(row["unit_id"]==u["id"] and row["primary_scope_cell_id"]==u["primary_scope_cell_id"],"Trace unit/scope mismatch")
        require(row["assessment_plan_id"] in u["assessment_plan_ids"],"Trace assessment mismatch")
        require(row["thread_ids"] and all(t in {f"T{i:02}" for i in range(1,14)} for t in row["thread_ids"]),"Invalid thread IDs")
        for anchor in row["scope_refs"]:
            field=anchor["field"];n=anchor["ordinal"];sid=anchor["scope_cell_id"]
            require(sid==row["primary_scope_cell_id"] and field in ("representative_outcomes","topics"),"Invalid scope anchor")
            require(1<=n<=len(sc[sid][field]) and sc[sid][field][n-1]==anchor["text"],"Stale scope anchor")
    print("Traceability anchors validated:",len(tc))
    if args.self_test:
        tests=[]
        bad=deepcopy(g);bad["requirements"][0]["groups"][0]["routes"][0]["all_of"]=["competency.missing.node"];tests.append(("missing source",bad,p,cov,b))
        bad=deepcopy(g);t=bad["requirements"][0]["target_id"];bad["requirements"][0]["groups"][0]["routes"][0]["all_of"]=[t];tests.append(("structural self-cycle",bad,p,cov,b))
        bad=deepcopy(p);bad["units"][0]["requirements"][0]["document_slots"]+=1;tests.append(("changed budget",g,bad,cov,b))
        bad=deepcopy(p);bad["units"][0]["requirements"].pop(0);tests.append(("missing direct row",g,bad,cov,b))
        bad=deepcopy(p);bad["introduction_order_witness"][0],bad["introduction_order_witness"][-1]=bad["introduction_order_witness"][-1],bad["introduction_order_witness"][0];tests.append(("invalid prior exposure",g,bad,cov,b))
        bad=deepcopy(p);row=next(r for u in bad["units"] for r in u["requirements"] if r["required_route_examples"]);row["required_route_examples"].pop();tests.append(("omitted alternate route",g,bad,cov,b))
        bad=deepcopy(cov);bad["cells"][0]["status"]="deferred_from_bounded_pilot";tests.append(("inflated/inconsistent scope",g,p,bad,b))
        for name,gg,pp,cc,bb in tests:
            try:check_plan(gg,pp,cc,bb,bp,seed)
            except (ValueError,jsonschema.ValidationError):print("Rejected:",name)
            else:raise AssertionError("Negative fixture passed: "+name)
        print("All negative fixtures rejected.")
    print("Planning checks passed. No material or learning results validated.")


if __name__=="__main__":
    main()
