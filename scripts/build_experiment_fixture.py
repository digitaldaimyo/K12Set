"""Create small toy token/demand data and deterministic manifests; no actual training text."""
from build_production_plan import ROOT
from experiment_reference import inventory,schedule,audit,hash_object
import json
OUT="curriculum/fixtures/experiment/fixture.json"

def build():
    def doc(id,grade,tokens,diff,owner=(),targets=(),demands=(),routes=()):
        return {"id":"fixture.doc."+id,"grade":grade,"tokens":tokens,"difficulty":diff,
                "owner_direct":list(owner),"substantive_targets":list(targets),"demands":list(demands),
                "routes":list(routes),"unmodeled_demands":[]}
    # Toy grade and difficulty purposely differ. r, a, b, c, d are abstract fixture skills.
    f={"artifact_scope":"planning_fixture","status":"isolated_never_train_or_assess","context_length":8,"batch_size":2,"repeat_count":16,"schedule_seed":7,
       "documents":[doc("root",0,[3,4],[1,0,1,0,0],["r"]),
                    doc("a",1,[5,6,7],[2,1,1,1,1],["a"],demands=["r"]),
                    doc("b",0,[8,9,10,11],[0,1,0,1,0],["b"]),
                    doc("c",3,[12,13,14,15,16],[1,3,2,1,2],["c"],demands=["r"]),
                    doc("d",12,[17,18,19,20,21,22,23],[4,4,4,3,4],["d"],demands=["c"]),
                    doc("review",4,[24,25],[1,2,2,1,0],targets=["r"],demands=[]),
                    doc("route_b",3,[26,27,28],[2,2,2,1,1],targets=["c"],demands=["b"],routes=[{"target":"c","group":"choice","route":"via_b"}]),
                    doc("context",2,[29],[0,0,0,0,None])],
       "requirements":[{"target":"a","groups":[{"id":"required","routes":[{"id":"r","all_of":["r"]}]}]},
                       {"target":"c","groups":[{"id":"required","routes":[{"id":"r","all_of":["r"]}]},
                                               {"id":"choice","routes":[{"id":"via_a","all_of":["a"]},{"id":"via_b","all_of":["b"]}]}]},
                       {"target":"d","groups":[{"id":"required","routes":[{"id":"c","all_of":["c"]}]}]}]}
    f["inventory"]=inventory(f)
    f["schedules"]={a:schedule(f,a) for a in "ABCDEF"}
    f["audits"]={a:audit(f,s) for a,s in f["schedules"].items()}
    return f

if __name__=="__main__":
    f=build();(ROOT/OUT).write_text(json.dumps(f,indent=2)+"\n")
    print({a:{k:v for k,v in audit.items() if k!="events"} for a,audit in f["audits"].items()})
