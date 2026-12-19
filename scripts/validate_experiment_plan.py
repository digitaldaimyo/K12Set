"""Planning-only schedule/config tests; no model, model score, GPU job or real corpus."""
import argparse
from copy import deepcopy
from itertools import combinations
from build_production_plan import read
from build_experiment_fixture import OUT,build
from experiment_reference import inventory,schedule,audit,readiness,tensor,hash_object,count_parameters,checkpoint_updates,insist

POLICY="curriculum/experiment/experiment_policy.json"

def validate_policy(p):
    insist(p["status"]=="proposed_not_authorized","unapproved execution")
    for m in p["model"]["models"]:
        insist(m["parameters"]==count_parameters(m["layers"],m["width"],m["vocab_size"],m["context_length"]),"wrong parameter count")
        insist(m["width"]%m["heads"]==0 and m["ffn_width"]==4*m["width"],"model shape mismatch")
        insist(m["vocab_size"]==p["tokenizer"]["vocab_size"] and m["context_length"]==p["training"]["context_length"],"model/tokenizer dimension mismatch")
    t=p["training"];b=p["estimated_budget"];ev=p["evaluation"]
    n=read("curriculum/production/production_slot_plan.json")["summary"]["slots"]
    insist(b["documents"]==n==1243 and b["occurrences"]==n*t["repeat_count"],"wrong inventory budget")
    insist(b["predicted_labels_including_eos"]==(b["unique_text_token_estimate"]+n)*t["repeat_count"],"wrong active labels")
    insist(b["padded_positions"]==b["occurrences"]*t["context_length"],"wrong padded budget")
    insist(t["microbatch_occurrences"]*t["gradient_accumulation"]==t["global_batch_occurrences"],"wrong accumulation")
    insist(b["occurrences"]%t["global_batch_occurrences"]==0 and b["optimizer_updates"]==b["occurrences"]//t["global_batch_occurrences"],"wrong updates")
    insist(b["checkpoint_updates"]==checkpoint_updates(b["optimizer_updates"],ev["checkpoint_fractions"]),"wrong checkpoints")
    a=read("curriculum/assessment/assessment_reservation_plan.json")["summary"]
    insist(ev["broad_dev_items"]==a["items_by_partition"]["development"] and ev["final_items"]==a["items_by_partition"]["final"] and ev["dense_sentinel_items"]==a["dense_sentinel_dev_items"],"assessment plan drift")
    broad=len(ev["broad_dev_fractions"]);dense=len(ev["checkpoint_fractions"])-broad
    insist(b["dev_responses_per_run"]==broad*ev["broad_dev_items"]+dense*ev["dense_sentinel_items"],"dev budget drift")
    insist(not ev["fixed_schedule_reads_scores"] and p["tokenizer"]["train_only"] and p["tokenizer"]["fit_once"] and b["gpu_hours_approved"]==b["spend_usd_approved"]==0,"unsafe policy")
    insist(p["schedule"]["credit_boundary"]=="prior_completed_optimizer_update" and p["schedule"]["strict_f_no_fallback"],"invalid F semantics")

def validate_fixture(f):
    insist(f["artifact_scope"]=="planning_fixture" and f["status"]=="isolated_never_train_or_assess","fixture promotion")
    insist(len({d["id"] for d in f["documents"]})==len(f["documents"]),"duplicate doc")
    insist(all(d["id"].startswith("fixture.doc.") for d in f["documents"]),"nonfixture doc")
    insist(f["inventory"]==inventory(f),"inventory/tensor drift")
    for a in "ABCDEF":
        s=f["schedules"][a]
        # audit independently reconstructs exact membership and earlier-update readiness before deterministic comparison.
        actual=audit(f,s)
        insist(actual==f["audits"][a],"delivered log mismatch")
        insist(s==schedule(f,a),"condition schedule not deterministic")
    results=f["audits"];metrics=("occurrences","updates","active_labels","padded_positions")
    insist(len({tuple(r[k] for k in metrics) for r in results.values()})==1,"unequal exposure/compute")
    insist(results["F"]["prerequisite_violations"]==0,"F violates prerequisite")
    insist(all(f["schedules"][a]["updates"]!=f["schedules"][b]["updates"] for a,b in combinations("ABCDEF",2)),"no-op intervention")
    # Test known AND/OR and same-update boundary without relying only on schedule generator.
    req={x["target"]:x["groups"] for x in f["requirements"]}
    c=next(d for d in f["documents"] if d["id"]=="fixture.doc.c")
    rb=next(d for d in f["documents"] if d["id"]=="fixture.doc.route_b")
    insist(readiness(c,{"r","a"},req)[0] and readiness(c,{"r","b"},req)[0] and not readiness(c,{"r"},req)[0] and not readiness(c,{"a","b"},req)[0],"AND/OR route semantics")
    insist(not readiness(rb,{"r","a","c"},req)[0] and readiness(rb,{"r","b","c"},req)[0],"named route must be available")
    # First batch cannot include direct a just because another element contains r in that same update.
    y=deepcopy(f["schedules"]["F"]);idx=next(i for i,b in enumerate(y["updates"]) if any(o.startswith("fixture.doc.a.copy.") for o in b));j=next(j for j,o in enumerate(y["updates"][idx]) if o.startswith("fixture.doc.a.copy."))
    y["updates"][0][0],y["updates"][idx][j]=y["updates"][idx][j],y["updates"][0][0]
    try:audit(f,y)
    except ValueError as e:insist("prior-update" in str(e),"unexpected same-update rejection")
    else:raise AssertionError("same-update prerequisite incorrectly accepted")

def main():
    a=argparse.ArgumentParser();a.add_argument("--self-test",action="store_true");args=a.parse_args()
    p=read(POLICY);f=read(OUT);validate_policy(p);validate_fixture(f)
    print("PASS: 6 distinct schedules; same 128 toy occurrences, 64 updates, 560 labels, 1,024 padded positions; F 0 violations")
    if args.self_test:
        tests=[
           ("fixture promoted",lambda x:x.update(artifact_scope="approved_training")),
           ("duplicate document",lambda x:x["documents"].append(deepcopy(x["documents"][0]))),
           ("overlength doc",lambda x:x["documents"][0]["tokens"].extend([40]*8)),
           ("changed token tensor",lambda x:x["documents"][0]["tokens"].append(42)),
           ("duplicate occurrence",lambda x:x["schedules"]["A"]["updates"][0].__setitem__(0,x["schedules"]["A"]["updates"][0][1])),
           ("lost occurrence",lambda x:x["schedules"]["C"]["updates"].pop()),
           ("wrong grade order",lambda x:x["schedules"]["B"]["updates"].reverse()),
           ("graph arm replaced by random",lambda x:x["schedules"]["F"].update(updates=x["schedules"]["A"]["updates"])),
           ("actual tensor mismatch",lambda x:x["audits"]["A"]["events"][0]["rows"][0].update(tensor_sha256="0"*64)),
           ("actual active labels mismatch",lambda x:x["audits"]["B"]["events"][0]["rows"][0].update(active_labels=99)),
           ("skipped optimizer step",lambda x:x["audits"]["C"]["events"][0].update(optimizer_success=False)),
           ("invalid cumulative exposure",lambda x:x["audits"]["F"]["events"][1].update(pre_exposure_sha256="0"*64)),
           ("changed difficulty",lambda x:x["documents"][0].update(difficulty=[None]*5)),
           ("unmodeled demand",lambda x:x["documents"][0]["unmodeled_demands"].append("unregistered")),
        ]
        for name,mutate in tests:
            y=deepcopy(f);mutate(y)
            try:validate_fixture(y)
            except (ValueError,KeyError) as e:print("PASS: rejected",name)
            else:raise AssertionError("accepted "+name)
        for name,mutate in [
           ("wrong parameters",lambda x:x["model"]["models"][0].update(parameters=1)),
           ("different active label budget",lambda x:x["estimated_budget"].update(predicted_labels_including_eos=1)),
           ("eval influences training",lambda x:x["evaluation"].update(fixed_schedule_reads_scores=True)),
           ("same-update credit",lambda x:x["schedule"].update(credit_boundary="within_batch")),
           ("unauthorized spend",lambda x:x["estimated_budget"].update(spend_usd_approved=100)),
        ]:
            y=deepcopy(p);mutate(y)
            try:validate_policy(y)
            except ValueError:print("PASS: rejected",name)
            else:raise AssertionError("accepted "+name)
        print("PASS: same-update denial; required AND, OR and named-route witness checks")
    print("No training, real corpus/tokenizer, actual delivery, model score or compute estimate measured.")

if __name__=="__main__":main()
