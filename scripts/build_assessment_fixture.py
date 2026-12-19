"""Public engineering-only fixture. All partitions below are simulated; never train/evaluate on this."""
from build_production_plan import ROOT, read, digest, object_digest
from build_assessment_plan import OUT
import json
import unicodedata

FIXTURE="curriculum/fixtures/assessment/fixture.json"

def normalize(s):
    return " ".join(unicodedata.normalize("NFC",s).casefold().split())

def keys(**overrides):
    out={k:[] for k in ["original_work_ids","template_family_ids","semantic_family_ids","world_instance_ids","private_parameter_family_ids","calibration_pair_ids"]}
    out.update(overrides)
    return out

def build():
    common={"schema_version":"0.7.0-draft","artifact_scope":"planning_fixture"}
    plan=read(OUT)
    # A public, artificial exercise that is explicitly excluded from all real partitions.
    target=next(r for r in plan["reservations"] if r["competency_id"]=="competency.math.add_counts" and r["construct"]=="direct" and r["partition"]=="development")
    prompt="Engineering fixture. Two baskets contain 2 and 3 toy tiles. How many tiles in total? Return a whole number."
    item={**common,"item_id":"fixture.item.1","revision":1,"reservation_id":target["reservation_id"],
      "plan_sha256":object_digest(plan),"partition":"fixture","actual_family_id":"fixture.family.sum",
      "primary_competency":{"competency_id":target["competency_id"],"revision":target["competency_revision"]},
      "constituent_competencies":[],"required_prior_competency_ids":["competency.math.count_list"],
      "construct":"direct","profile":target["profile"],"prompt":prompt,"prompt_sha256":digest(prompt.encode()),
      "response_format":"short_answer","novelty_shift":"Fixture only; no actual novelty claim.","givens_basis":"All values explicit in toy fixture.",
      "difficulty_evidence":"Uncalibrated illustrative count addition.","route":None,"family_keys":keys(template_family_ids=["fixture.template.sum"]),
      "provenance_refs":[],"rights_decision_refs":[],"answer_record_id":"fixture.key.1","qa_review_refs":[],"status":"fixture_only"}
    answer={**common,"answer_id":"fixture.key.1","revision":1,"item_id":item["item_id"],"item_revision":1,"prompt_sha256":item["prompt_sha256"],
      "partition":"fixture","scorer_id":"fixture.exact_count_sum","scorer_version":"1","scorer_config_sha256":digest(b"fixture.exact_count_sum.v1"),
      "independent_oracle_or_rubric_ref":"fixture.sum_by_enumeration","expected_result":5,"accepted_alternatives":[],"normalization_rule":"strip whitespace; nonnegative ASCII integer",
      "units_or_tolerance_rule":"exact integer, no tolerance","disqualifiers":["non-integer output"],"components":[{"component_id":"value","criterion":"Exact total count","mandatory":True,"weight":1}],
      "answerability":"answerable","author_id":"fixture.author","verifier_id":"fixture.verifier","status":"fixture_only"}
    def node(id,partition,text,**family):
        return {"record_id":id,"actual_family_id":"family."+id,"artifact_scope":"planning_fixture","partition":partition,
                "canonical_digest":digest(text.encode()),"normalized_digest":digest(normalize(text).encode()),"family_keys":keys(**family)}
    # These labels are exclusively a simulated graph, not a real split.
    records=[node("sim.train.a","train","TRAIN SIMULATION A",original_work_ids=["sim.work.train"]),
             node("sim.train.b","train","TRAIN SIMULATION B",template_family_ids=["sim.template.train"]),
             node("sim.dev.a","development","DEV SIMULATION A",world_instance_ids=["sim.world.dev"]),
             node("sim.final.a","final","FINAL SIMULATION A",semantic_family_ids=["sim.semantic.final"]),
             node("sim.fixture.a","fixture","FIXTURE EXCLUDED",template_family_ids=["sim.template.fixture"])]
    manifest={**common,"manifest_id":"fixture.simulated_manifest","status":"simulation_only","records":records,
              "edges":[{"left":"sim.train.a","right":"sim.train.b","relationship":"same source-derived task family","kind":"hard","resolution":"hard_confirmed","evidence_ref":"fixture.edge"}],
              "audit_recipe_sha256":digest(b"fixture.union_find.v1"),"audit_status":"fixture_only","reviewer_id":"fixture.auditor"}
    # Simulated manifest loader returns node ids only, never texts or training data.
    return {"status":"isolated_test_fixture_never_train_or_assess","item":item,"answer":answer,"simulated_manifest":manifest,
            "simulated_train_allowlist":["sim.train.a","sim.train.b"],
            "scorer_cases":[{"response":"5","expected":1},{"response":" 05 ","expected":1},{"response":"4","expected":0},{"response":"5 tiles","expected":0},{"response":"","expected":0}]}

if __name__=="__main__":
    (ROOT/FIXTURE).write_text(json.dumps(build(),ensure_ascii=False,indent=2)+"\n")
