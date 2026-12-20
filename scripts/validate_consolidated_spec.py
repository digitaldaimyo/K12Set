"""Offline public design audit. Never perform acquisition, generation or model training."""
import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from jsonschema import Draft202012Validator, ValidationError

ROOT = Path(__file__).resolve().parents[1]
PHASES = ("pilot", "acquisition", "production", "assessment", "experiment")
BUILDERS = ("acquisition_match_plan", "production_plan", "production_fixture",
            "assessment_plan", "assessment_fixture", "experiment_fixture")


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def obj_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def schema(name, record):
    Draft202012Validator(read(f"schemas/{name}.schema.json")).validate(record)


def verify_public_plans():
    for path in ROOT.joinpath("curriculum").rglob("*.json"):
        read(path.relative_to(ROOT))
    schemas = list(ROOT.joinpath("schemas").glob("*.json"))
    for path in schemas:
        Draft202012Validator.check_schema(read(path.relative_to(ROOT)))
    reg = read("curriculum/pilot/competency_registry.json")
    plan = read("curriculum/pilot/instructional_unit_plan.json")
    scope = read("curriculum/pilot/scope_coverage.json")
    match = read("curriculum/acquisition/source_to_requirement_plan.json")
    production = read("curriculum/production/production_slot_plan.json")
    assessment = read("curriculum/assessment/assessment_reservation_plan.json")
    exp = read("curriculum/experiment/experiment_policy.json")["estimated_budget"]
    comps = {c["id"] for c in reg["competencies"]}
    require(len(comps) == len(reg["competencies"]) == 78, "competency inventory")
    require(sum(len(r["all_of"]) for target in reg["requirements"]
                for group in target["groups"] for r in group["routes"]) == 106, "structural links")
    require(len(reg["requirements"]) == 58 and len(reg["supports"]) == 32, "graph counts")
    rows = {r["id"]: (u, r) for u in plan["units"] for r in u["requirements"]}
    require(len(plan["units"]) == 50 and len(rows) == 411, "unit/row inventory")
    require(Counter(c["status"] for c in scope["cells"]) ==
            {"selected_partial": 49, "deferred_from_bounded_pilot": 10,
             "cross_domain_application_only": 6}, "scope status")
    require({m["requirement_id"] for m in match["matches"]} == set(rows), "matching coverage")
    require(len(match["matches"]) == len(rows), "duplicate matching row")
    require(all(not m["approved_item_ids"] for m in match["matches"]), "approved item in discovery plan")
    require(not read("curriculum/acquisition/source_item_registry.json")["items"], "not empty source registry")
    slots = production["slots"]
    require(len({s["slot_id"] for s in slots}) == len(slots) == 1243, "slots")
    require(Counter(s["requirement_id"] for s in slots) ==
            {i: r["document_slots"] for i, (_, r) in rows.items()}, "slot counts per row")
    for s in slots:
        u, r = rows[s["requirement_id"]]
        require((s["unit_id"], s["role"], s["target_competency_ids"]) ==
                (u["id"], r["role"], r["target_competency_ids"]), "slot lineage")
        require(s["status"] == "unfilled_design_only", "design slot filled")
    require(Counter(s["role"] for s in slots) ==
            {"direct_instruction":172,"worked_application":440,"controlled_application":156,
             "contextual_reading":200,"reinforcement":224,"integration":51}, "role budget")
    require(sum(bool(s["reserved_routes"]) for s in slots) == 12, "reserved route count")
    totals = {k: sum(s["token_envelope_estimate"][k] for s in slots)
              for k in ("min", "target", "max")}
    require(totals == {"min":132470,"target":233305,"max":374230}, "token estimate")
    reservations = assessment["reservations"]
    require(len({r["reservation_id"] for r in reservations}) == len(reservations) == 394,
            "assessment reservation count")
    require(all(r["competency_id"] in comps and r["status"] == "reservation_only_no_items"
                for r in reservations), "assessment lineage")
    for partition, items in (("development",776),("final",1552)):
        subset = [r for r in reservations if r["partition"] == partition]
        require(sum(r["planned_items"] for r in subset) == items and
                sum(r["planned_independent_families"] for r in subset) == 394, "assessment budget")
        for construct in ("direct", "near_transfer"):
            require({r["competency_id"] for r in subset if r["construct"] == construct} == comps,
                    "primary construct coverage")
    require(exp["occurrences"] == len(slots)*16 and exp["optimizer_updates"] == len(slots)
            and exp["predicted_labels_including_eos"] == (totals["target"]+len(slots))*16
            and exp["padded_positions"] == len(slots)*16*768, "training budget")
    require(exp["dev_responses_per_run"] == 2712 and exp["final_responses_per_confirmation_run"] == 1552,
            "response budget")
    state = read("curriculum/handoff/implementation_plan.json")
    issues = read("curriculum/handoff/audit_registry.json")["issues"]
    issue_ids = {i["id"] for i in issues}
    gates = {g["id"] for g in state["gates"]}
    require(len(issue_ids) == len(issues) == 16 and not any(i["operationally_closed"] for i in issues),
            "audit issue inventory")
    require(all(i["gate"] in gates for i in issues), "unknown gate")
    require(state["authorization_scope"] == "specification_only"
            and state["approved_spend_usd"] == state["approved_gpu_hours"] == 0
            and all(g["status"] == "not_approved" and g["approval_ref"] is None for g in state["gates"]),
            "authorization drift")
    seen = set()
    for task in state["tasks"]:
        require(task["id"] not in seen and set(task["depends_on"]) <= seen
                and set(task["issue_ids"]) <= issue_ids and task["authorization_gate"] in gates
                and task["status"] == "not_started", "task links/order/state")
        seen.add(task["id"])
    require(len(seen) == 14 and len(gates) == 7, "handoff size")
    print(f"PASS: {len(schemas)} schema definitions, independent cross-phase lineage/count/budget audit; 16 issues, 14 tasks, 7 unapproved gates")


def training_fixture_contracts():
    """Adapt synthetic traces to schema-shaped examples; not an independently observed real trace."""
    f = read("curriculum/fixtures/experiment/fixture.json")
    docs = {d["id"]: d for d in f["documents"]}
    tag = obj_hash({"test_only": True})
    common = {"schema_version":"0.8.0-draft","artifact_scope":"planning_fixture"}
    inv = dict(common, inventory_id="fixture.inventory", corpus_sha256=obj_hash(f["documents"]),
               tokenizer_sha256=tag, serialization_sha256=tag, repeat_count=f["repeat_count"],
               context_length=f["context_length"], status="fixture_only", occurrences=[
                   dict(occurrence_id=o["id"],doc_id=o["document_id"],revision=1,
                        copy_index=o["copy"], record_sha256=obj_hash(docs[o["document_id"]]),
                        metadata_sha256=obj_hash(docs[o["document_id"]]),
                        tensor_sha256=o["tensor_sha256"],active_labels=o["active_labels"])
                   for o in f["inventory"]])
    schema("training_occurrence_inventory", inv)
    occurrences = {o["occurrence_id"]: o for o in inv["occurrences"]}
    schedules = {}
    for condition, audit in f["audits"].items():
        updates = []
        seen = []
        for e in audit["events"]:
            ids = [r["occurrence_id"] for r in e["rows"]]
            seen.extend(ids)
            labels = sum(occurrences[i]["active_labels"] for i in ids)
            update = dict(index=e["update"],occurrence_ids=ids,
                          pre_exposure_sha256=e["pre_exposure_sha256"],
                          route_witness_refs=[obj_hash(w) for r in e["rows"] for w in r["route_witnesses"]],
                          active_label_count=labels,cumulative_label_count=e["cumulative_active_labels"],
                          padded_positions=e["padded_positions"])
            updates.append(update)
            event = dict(common, run_id="fixture.run."+condition,condition=condition,
                         update=e["update"],occurrence_ids=ids,
                         realized_tensor_sha256s=[r["tensor_sha256"] for r in e["rows"]],
                         active_labels=labels,padded_positions=e["padded_positions"],microbatches=1,
                         optimizer_success=e["optimizer_success"],learning_rate=0.0,summed_nll=None,
                         grad_norm=None,cumulative_active_labels=e["cumulative_active_labels"],
                         elapsed_seconds=0.0)
            schema("training_update_event", event)
            require(event["realized_tensor_sha256s"] == [occurrences[i]["tensor_sha256"] for i in ids],
                    "fixture tensor mismatch")
        require(Counter(seen) == Counter(occurrences.keys()), "fixture occurrence coverage")
        require([u["occurrence_ids"] for u in updates] == f["schedules"][condition]["updates"],
                "fixture schedule mismatch")
        result = dict(common, condition=condition,algorithm_version="fixture-reference",
                      inventory_sha256=obj_hash(inv),policy_sha256=tag,graph_sha256=obj_hash(f["requirements"]),
                      schedule_seed=str(f["schedule_seed"]),batch_size=f["batch_size"],updates=updates,
                      audit_ref="fixture.audit."+condition,status="fixture_only")
        schema("training_schedule_manifest", result)
        schedules[condition] = result
    run = dict(common,run_id="fixture.run.F",pair_id="fixture.pair",stage="engineering",
               condition="F",init_seed=0,init_sha256=tag,schedule_sha256=obj_hash(schedules["F"]),
               config_sha256=tag,inventory_sha256=obj_hash(inv),corpus_sha256=inv["corpus_sha256"],
               tokenizer_sha256=tag,environment_sha256=tag,code_sha256=tag,
               private_split_attestation_ref="fixture.not_an_attestation",
               evaluation_policy_sha256=tag,budget_approval_ref="fixture.not_an_approval",
               checkpoint_refs=[],status="planned",protocol_version="fixture-reference")
    schema("training_run_manifest", run)
    print("PASS: synthetic inventory, six schedule manifests, 384 simulated update events and run contract")
    return inv, schedules["F"], run


def scope_tests(inv, schedule, run):
    assessment = read("curriculum/fixtures/assessment/fixture.json")["simulated_manifest"]
    f = read("curriculum/fixtures/production/fixture.json")
    tests = [
        ("training_occurrence_inventory",inv,lambda r:r.update(status="approved_frozen")),
        ("training_occurrence_inventory",inv,lambda r:r.update(artifact_scope="approved_training")),
        ("training_schedule_manifest",schedule,lambda r:r.update(status="audited_frozen")),
        ("training_schedule_manifest",schedule,lambda r:r.update(artifact_scope="approved_training")),
        ("training_run_manifest",run,lambda r:r.update(stage="confirmation")),
        ("assessment_partition_manifest",assessment,lambda r:r.update(artifact_scope="protected_manifest",status="frozen",audit_status="passed")),
        ("assessment_partition_manifest",assessment,lambda r:r["records"][0].update(artifact_scope="approved_training")),
        ("assessment_partition_manifest",assessment,lambda r:r.update(status="frozen")),
        ("controlled_world",f["world"],lambda r:r.update(channel="train")),
        ("controlled_world",f["world"],lambda r:r.update(artifact_scope="production")),
        ("world_projection",f["projection"],lambda r:r.update(channel="test")),
        ("world_projection",f["projection"],lambda r:r.update(artifact_scope="production")),
        ("quality_review",f["review"],lambda r:r.update(decision="eligible_candidate")),
        ("quality_review",f["review"],lambda r:r.update(artifact_scope="production")),
    ]
    # Structurally live-shaped, invented record only; validation does not approve it.
    mock = deepcopy(assessment)
    mock.update(artifact_scope="protected_manifest",status="frozen",audit_status="passed")
    mock["records"] = [r for r in mock["records"] if r["partition"] in ("train", "development", "final")]
    mock["edges"] = []  # scope validation only; no live family audit claimed
    for record in mock["records"]:
        record["artifact_scope"] = "approved_training" if record["partition"] == "train" else "protected_assessment"
    schema("assessment_partition_manifest", mock)
    tests.extend([
        ("assessment_partition_manifest",mock,lambda r:r.update(audit_status="pending")),
        ("assessment_partition_manifest",mock,lambda r:r["records"][0].update(partition="final")),
        ("assessment_partition_manifest",mock,lambda r:r["records"][0].update(partition="quarantine")),
    ])
    for name, record, modify in tests:
        schema(name, record)
        changed = deepcopy(record)
        modify(changed)
        try:
            schema(name, changed)
        except ValidationError:
            pass
        else:
            raise AssertionError(f"accepted invalid scope/status case in {name}")
    print(f"PASS: {len(tests)} adversarial fixture/production boundary mutations rejected")


def run_script(root, filename, *args):
    result = subprocess.run([sys.executable, str(root / "scripts" / filename), *args],
                            cwd=root, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"{filename} failed:\n{result.stdout}\n{result.stderr}")
    return result.stdout


def rebuild():
    def snapshot(root):
        return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (root / "curriculum").rglob("*.json")}
    before = snapshot(ROOT)
    with tempfile.TemporaryDirectory(prefix="k12set-design-audit-") as d:
        copy = Path(d) / "spec"
        shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns("__pycache__", ".git"))
        for builder in BUILDERS:
            run_script(copy,"build_"+builder+".py")
        require(snapshot(copy) == before, "rebuild changed public plan bytes")
    require(snapshot(ROOT) == before, "source tree changed during rebuild")
    print("PASS: six deterministic builders reproduced all public JSON bytes in temporary copy")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--rebuild", action="store_true")
    args = parser.parse_args()
    verify_public_plans()
    examples = training_fixture_contracts()
    for phase in PHASES:
        stdout = run_script(ROOT, f"validate_{phase}_plan.py", *(["--self-test"] if args.self_test else []))
        print(f"PASS: {phase} phase validator ({sum('rejected' in l.lower() for l in stdout.splitlines())} rejection checks reported)")
    if args.self_test:
        scope_tests(*examples)
    if args.rebuild:
        rebuild()
    print("DESIGN CHECKS ONLY — no pedagogical validity, rights, actual assessment, corpus, model or operational gate certified.")


if __name__ == "__main__":
    main()
