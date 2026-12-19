"""Build a deliberately isolated contract/record example, not training material."""
from build_production_plan import ROOT, OUTPUT, read, digest, object_digest

OUT = ROOT / "curriculum/fixtures/production/fixture.json"
def make():
    slot_plan = read(OUTPUT)
    slot = next(s for s in slot_plan["slots"] if s["slot_id"] ==
                "unit.pilot.g03.math.req.c04_controlled.slot.001")
    version = "0.6.0-draft"
    common = {"schema_version":version,"artifact_scope":"planning_fixture"}
    target = "competency.math.divide_whole"
    prior = "competency.math.multiply_whole"
    facts = [
        {"fact_id":"f.total","subject":"storehouse","predicate":"counter_total","value":24,"unit":"counter","valid_time":"initial","channel":"fixture","dependency_fact_ids":[]},
        {"fact_id":"f.trays","subject":"storehouse","predicate":"tray_count","value":6,"unit":"tray","valid_time":"initial","channel":"fixture","dependency_fact_ids":[]},
        {"fact_id":"f.hidden","subject":"other_shelf","predicate":"counter_total","value":91,"unit":"counter","valid_time":"initial","channel":"private","dependency_fact_ids":[]},
    ]
    rules = [{"rule_id":"r.equal","statement":"All counters are distributed equally among all trays, with none left over."}]
    world = {**common,"instance_id":"fixture.world.storehouse","family_id":"fixture.family.storage",
             "rules_revision":"fixture.1","generator_id":"fixture.static","seed":0,"channel":"fixture",
             "facts":facts,"rules":rules,"invariants":["whole nonnegative counter total","positive tray count","exact grouping"]}
    projection = {**common,"projection_id":"fixture.reveal.1","instance_id":world["instance_id"],
                  "world_sha256":object_digest(world),"channel":"fixture","authorized_slot_id":slot["slot_id"],
                  "allowed_fact_ids":["f.total","f.trays"],"allowed_rule_ids":["r.equal"],"facts":facts[:2],"rules":rules}
    # The small deterministic renderer is deliberately distinct from the subtraction oracle.
    total,trays = [f["value"] for f in projection["facts"]]
    quotient = total // trays
    givens=f"In a fictional storehouse, {total} counters are divided equally among {trays} trays, with none left over."
    derivation=f"Because {trays} × {quotient} = {total}, each tray receives {quotient} counters."
    text=f"{givens} How many counters go in each tray? {derivation}"
    def span(phrase):
        start=text.index(phrase)
        return {"start":start,"end":start+len(phrase)}
    contract={**common,"contract_id":"fixture.contract.1","revision":1,"slot_id":slot["slot_id"],
      "ledger_sha256":slot_plan["ledger_sha256"],"brief_sha256":slot["brief_hash"],
      "pathway":"programmatic","role":slot["role"],"profile":slot["validation_profile"],
      "competency_contract_refs":[{"id":target,"revision":1}],"allowed_prior_competencies":[prior],
      "approved_source_item_ids":[],"reference_evidence_ids":[],"rights_decision_ids":[],
      "world_projection_id":projection["projection_id"],"reserved_routes":slot["reserved_routes"],
      "role_brief":"Fixture only: name a group size and explain inverse multiplication.",
      "stage_brief":"Grade 3 exact whole-quantity grouping; fixture is shorter than planned estimate.",
      "variation_axis":"given total and group count", "parameter_constraints":"Nonnegative total <=999; positive divisor; exact quotient.",
      "exclusions":["No remainder; no hidden facts; no assessment content"],
      "expected_token_envelope":slot["token_envelope_estimate"],"generator_recipe_id":"fixture.static_renderer",
      "oracle_id":"fixture.repeated_removal","prompt_or_template_sha256":digest(b"fixture.static_renderer.v1"),
      "runtime_config":"Python fixture, no external requests","max_semantic_attempts":1,
      "authorized_cost_usd":0,"assessment_access":"denied"}
    doc={**common,"document_id":"fixture.doc.grouping","revision":1,"slot_id":slot["slot_id"],"requirement_id":slot["requirement_id"],
      "unit_id":slot["unit_id"],"unit_revision":slot["unit_revision"],"ledger_sha256":slot_plan["ledger_sha256"],
      "role":slot["role"],"grade":slot["grade"],"language":"en","genre":"worked_problem","pathway":"programmatic",
      "authorship":"programmatic_template","text":text,"text_sha256":digest(text.encode()),
      "provenance":{"source_parts":[],"reference_evidence_ids":[],"author_or_generator_run_id":"fixture.run.1",
                    "contract_id":contract["contract_id"],"rights_decision_ids":[],"normalization_recipe":"fixture.nfc_lf","transformation_refs":[]},
      "families":{"original_work_ids":[],"source_family_ids":[],"template_family_ids":["fixture.template.grouping"],
                  "semantic_family_ids":["fixture.semantic.exact_group_size"],"world_instance_ids":[world["instance_id"]]},
      "exposures":[{"subject_id":target,"kind":"guided_application","span":span(derivation),"rationale":"Names the equal group size with an explicit multiplication witness."}],
      "required_prior_competency_ids":[prior],"unmodeled_demands":[],
      "routes":[{"target_id":target,"group_id":"quotient","route_id":"inverse_product","span":span(derivation)}],
      "world_projection_id":projection["projection_id"],
      "world_assertions":[{"span":span(givens),"fact_ids":["f.total","f.trays"],"derivation_ref":None,"statement":givens},
                          {"span":span(derivation),"fact_ids":["f.total","f.trays"],"derivation_ref":"r.equal","statement":derivation}],
      "difficulty":{"linguistic":1,"conceptual":2,"reasoning_depth":1,"context_dependency":1,"independence":0,"estimated_min_steps":1,
                    "rationale":"Illustrative fixture ratings, not calibrated."},"validation_profile":slot["validation_profile"]}
    review={**common,"review_id":"fixture.review.1","document_id":doc["document_id"],"revision":doc["revision"],
            "record_sha256":object_digest(doc),"text_sha256":doc["text_sha256"],"reviewer_id":"fixture.checker","author_id":"fixture.renderer",
            "review_kind":"fixture_only","profile":doc["validation_profile"],
            "checks":[{"gate_id":f"Q{i}","outcome":"pass","evidence":"Simulated fixture result, NOT a real approval","severity":"hard"} for i in range(6)],
            "rubric":{d:2 for d in ["outcome_alignment","role_evidence","prerequisite_stage","correctness_completeness","coherence_clarity","variation_novelty"]},
            "decision":"fixture_pass","reviewed_at":"2026-12-19T00:00:00Z"}
    return {"status":"isolated_test_fixture_never_train","world":world,"projection":projection,"generation_contract":contract,"document":doc,"review":review}

if __name__=="__main__":
    import json
    OUT.write_text(json.dumps(make(),ensure_ascii=False,indent=2)+"\n")
