"""Validate P8 planning contracts only. No jobs dispatched, no grants authenticated."""
import argparse
from collections import Counter
from copy import deepcopy
from functools import lru_cache
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError

ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "curriculum/operations/operations_policy.json"
FIXTURE = ROOT / "curriculum/fixtures/operations/fixture.json"
DIMENSIONS = {"usd_micros", "external_requests", "input_tokens", "output_tokens",
              "source_bytes", "worker_seconds", "reviewer_minutes", "selected_documents",
              "assessment_items", "gpu_seconds"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def object_digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


@lru_cache(maxsize=None)
def schema_validator(name):
    schema = load(ROOT / "schemas" / f"{name}.schema.json")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def validate_schema(name, value):
    schema_validator(name).validate(value)


def parse_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def validate_policy(policy):
    require(policy["status"] == "proposed_no_live_authorization"
            and policy["approval_scope"] == "specification_only", "planning authorization drift")
    require(set(policy["real_limits"]) == DIMENSIONS
            and not any(policy["real_limits"].values())
            and set(policy["budget_dimensions"]) == DIMENSIONS
            and policy["approved_live_concurrency"] == 0, "real resources approved")
    require(policy["required_gate_attestation"] and policy["authenticated_owner_authority_required"]
            and policy["public_ledger_prohibited"] and all(policy["quota_policy"].values()),
            "approval/quota/isolation guard removed")
    fixture = policy["fixture_policy"]
    require(fixture["scope"] == "planning_fixture" and fixture["gate"] == "G0"
            and fixture["namespace"] == "fixture_only"
            and fixture["real_usage_must_be_zero"]
            and set(fixture["external_actions_allowed"]) == {"offline_compute", "fake_provider"},
            "fixture authority drift")
    kinds = {op["kind"]: op for op in policy["operations"]}
    require(len(kinds) == len(policy["operations"]) == 24, "duplicate/missing operation")
    gates = {f"G{i}" for i in range(1, 7)}
    require(all(set(op["live_gates"]) <= gates and op["live_gates"]
                and set(op["allowed_live_channels"]) <= {"control","train","development","final","release"}
                and op["allowed_live_channels"]
                and op["live_output_namespace"] != "fixture_only"
                and "fake_provider" not in op["allowed_live_actions"]
                for op in kinds.values()), "real operation scope drift")
    require(kinds["discover_metadata"]["live_gates"] == ["G1", "G2", "G3"]
            and kinds["extract_eligible"]["live_gates"] == ["G2", "G3"]
            and "exact_item_action_permission" in kinds["extract_eligible"]["required_additional_prerequisites"],
            "source retrieval eligibility drift")
    require(kinds["run_development"]["live_gates"] == ["G4"]
            and kinds["evaluate_development"]["live_gates"] == ["G4"]
            and kinds["run_confirmation"]["live_gates"] == ["G5"]
            and kinds["evaluate_final"]["live_gates"] == ["G5"]
            and kinds["evaluate_final"]["allowed_live_channels"] == ["final"]
            and kinds["evaluate_development"]["allowed_live_channels"] == ["development"]
            and kinds["publish_artifact"]["live_gates"] == ["G6"], "late gate drift")
    require(kinds["author_document"]["worker_role"] != kinds["validate_document"]["worker_role"]
            and kinds["author_assessment"]["worker_role"] != kinds["verify_assessment"]["worker_role"]
            and kinds["author_document"]["live_output_namespace"] !=
            kinds["author_assessment"]["live_output_namespace"], "role/namespace conflation")
    states = policy["state_transitions"]
    require(all(dst in states for targets in states.values() for dst in targets), "unknown state")
    require(all(not states[s] for s in ("succeeded", "failed", "quarantined", "cancelled")),
            "terminal result can reopen")
    require("ready" not in states["unknown_effect"] and "leased" not in states["unknown_effect"]
            and "running" not in states["unknown_effect"], "ambiguous effect bypasses reconciliation")
    require(policy["max_semantic_attempts"] == 3, "P4 retry cap drift")
    return kinds


def validate_fixture(f, policy, *, now=datetime(2026, 1, 1, 12, tzinfo=timezone.utc)):
    """Check a declared *invented* plan at fixed simulation time, not execution authority."""
    catalog = validate_policy(policy)
    require(f["status"] == "isolated_contract_fixture_not_executed", "fixture promoted")
    approval = f["approval"]
    validate_schema("operation_approval_envelope", approval)
    require(approval["artifact_scope"] == "planning_fixture"
            and approval["decision"] == "simulation_only", "not a fixture envelope")
    require(approval["policy_sha256"] == file_digest(POLICY), "stale fixture policy")
    require(approval["scope_manifest_sha256"] == object_digest(f["scope_manifest"])
            and approval["proposal_sha256"] == object_digest(f["proposal"]), "unbound proposal/scope")
    require(parse_time(approval["not_before"]) <= now < parse_time(approval["expires_at"]),
            "simulation outside allowed interval")
    require(f["scope_manifest"]["artifact_scope"] == f["input_manifest"]["artifact_scope"] ==
            "planning_fixture", "wrong manifest scope")
    require(approval["max_in_flight"] <= policy["fixture_policy"]["max_in_flight_jobs_proposed"]
            and approval["max_attempts_per_job"] <= policy["fixture_policy"]["max_attempts_proposed"]
            and approval["caps"]["worker_seconds"] <=
            policy["fixture_policy"]["max_worker_seconds_proposed_per_fixture_campaign"], "fixture limit")
    seen = set()
    aggregate = Counter()
    targets = {(x["target_id"],x["target_revision"],x["channel"]) for x in f["scope_manifest"]["targets"]}
    for job in f["jobs"]:
        validate_schema("operation_job_intent", job)
        require(job["artifact_scope"] == "planning_fixture" and job["gate"] == approval["gate"],
                "job scope/gate")
        require(job["job_id"] == object_digest({k:v for k,v in job.items() if k != "job_id"}),
                "job identity mismatch")
        require(job["job_id"] not in seen and set(job["dependency_job_ids"]) <= seen
                and job["dependency_job_ids"] == sorted(job["dependency_job_ids"]), "duplicate/order/dependency")
        require(job["requested_actions"] == sorted(job["requested_actions"]), "noncanonical actions")
        require(job["policy_sha256"] == approval["policy_sha256"]
                and job["target_scope_sha256"] == approval["scope_manifest_sha256"]
                and job["input_manifest_sha256"] == object_digest(f["input_manifest"]),
                "stale policy/manifest reference")
        require((job["target_id"],job["target_revision"],job["channel"]) in targets, "target not allowlisted")
        require(job["operation"] in approval["allowed_operations"]
                and catalog[job["operation"]]["fixture_adapter_allowed"]
                and set(job["requested_actions"]) <= set(approval["allowed_actions"])
                and job["output_namespace"] in approval["allowed_output_namespaces"]
                and job["channel"] in approval["allowed_channels"]
                and 1 <= job["max_attempts"] <= approval["max_attempts_per_job"], "grant scope mismatch")
        aggregate.update(job["requested_resources"])
        seen.add(job["job_id"])
    require(len(seen) == 4, "fixture job count")
    # A conservative reservation check for this single planned pass; not a real transactional ledger.
    require(all(aggregate[d] <= approval["caps"][d] for d in DIMENSIONS), "planned first-pass cap exceeded")
    packet = f["packet_example"]
    require(packet["status"] == "illustrative_not_actual_report_or_approval"
            and not any(v for k,v in packet.items() if k.startswith("real_")), "fabricated real metric")
    return len(seen)


def rekey(job):
    job["job_id"] = object_digest({k:v for k,v in job.items() if k != "job_id"})


def test_fixture(f, policy):
    def edit_last(x, **updates):
        x["jobs"][-1].update(updates)
        rekey(x["jobs"][-1])

    mutants = [
        ("fixture grant promoted", lambda x:x["approval"].update(decision="approved")),
        ("real grant without owner evidence", lambda x:x["approval"].update(
            artifact_scope="live_grant",decision="approved")),
        ("fixture grant late gate", lambda x:x["approval"].update(gate="G5")),
        ("fixture paid quota", lambda x:x["approval"]["caps"].update(usd_micros=1)),
        ("fixture actual external quota", lambda x:x["approval"]["caps"].update(external_requests=1)),
        ("fixture expired", lambda x:x["approval"].update(expires_at="2026-01-01T01:00:00Z")),
        ("stale policy", lambda x:x["approval"].update(policy_sha256="0"*64)),
        ("unbound proposal", lambda x:x["proposal"].update(description="changed")),
        ("wrong target scope", lambda x:x["scope_manifest"].update(artifact_scope="live_operation")),
        ("duplicate job", lambda x:x["jobs"].append(deepcopy(x["jobs"][-1]))),
        ("unknown dependency", lambda x:edit_last(x,dependency_job_ids=["0"*64])),
        ("stale job digest", lambda x:x["jobs"][-1].update(target_revision=2)),
        ("out of scope target", lambda x:edit_last(x,target_id="fixture.unapproved_target")),
        ("real output namespace", lambda x:edit_last(x,output_namespace="final_eval_private")),
        ("fixture final channel", lambda x:edit_last(x,channel="final")),
        ("fixture grant final channel", lambda x:x["approval"].update(allowed_channels=["final"])),
        ("real action in fixture", lambda x:edit_last(x,requested_actions=["approved_provider_call"])),
        ("unapproved operation", lambda x:edit_last(x,operation="publish_artifact")),
        ("too many attempts", lambda x:edit_last(x,max_attempts=4)),
        ("cap exceeded", lambda x:x["approval"]["caps"].update(worker_seconds=1)),
        ("simulated real result", lambda x:x["packet_example"].update(real_selected_documents=1)),
    ]
    for name, mutate in mutants:
        bad = deepcopy(f)
        mutate(bad)
        try:
            validate_fixture(bad, policy)
        except (ValidationError, ValueError, KeyError):
            pass
        else:
            raise AssertionError(f"accepted invalid fixture: {name}")
    policy_mutants = [
        ("live spend", lambda p:p["real_limits"].update(usd_micros=1)),
        ("live fixture gate", lambda p:p["operations"][0]["live_gates"].append("G0")),
        ("premature final", lambda p:next(o for o in p["operations"] if o["kind"]=="evaluate_final")["live_gates"].append("G4")),
        ("unknown effect direct retry", lambda p:p["state_transitions"]["unknown_effect"].append("ready")),
        ("terminal replay", lambda p:p["state_transitions"]["succeeded"].append("ready")),
        ("no owner auth", lambda p:p.update(authenticated_owner_authority_required=False)),
    ]
    for name, mutate in policy_mutants:
        bad = deepcopy(policy)
        mutate(bad)
        try:
            validate_policy(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"accepted invalid policy: {name}")
    # Pure contract-shape testing only, not a real authorized job or dispatch.
    template = deepcopy(f["jobs"][0])
    count = 0
    for op in policy["operations"]:
        live = dict(template, artifact_scope="live_operation", operation=op["kind"],
                    gate=op["live_gates"][0], channel=op["allowed_live_channels"][0],
                    worker_role=op["worker_role"], output_namespace=op["live_output_namespace"],
                    requested_actions=[op["allowed_live_actions"][0]])
        live["requested_resources"] = dict.fromkeys(DIMENSIONS, 1)
        rekey(live)
        validate_schema("operation_job_intent", live)
        for changed in (dict(live, gate="G0"), dict(live, worker_role="fixture_worker"),
                        dict(live, channel="fixture"), dict(live, output_namespace="fixture_only")):
            rekey(changed)
            try:
                validate_schema("operation_job_intent", changed)
            except ValidationError:
                count += 1
            else:
                raise AssertionError("live-shaped synthetic intent accepted fixture authority")
        wrong_phase = next((g for g in ("G1","G2","G3","G4","G5","G6") if g not in op["live_gates"]),None)
        if wrong_phase:
            changed = dict(live, gate=wrong_phase)
            rekey(changed)
            try:
                validate_schema("operation_job_intent", changed)
            except ValidationError:
                count += 1
            else:
                raise AssertionError("wrong live gate accepted")
    print(f"PASS: {len(mutants)+len(policy_mutants)+count} adversarial scope, lineage, quota, gate and state mutations; all 24 synthetic live-shaped operation contracts checked")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    policy, fixture = load(POLICY), load(FIXTURE)
    count = validate_fixture(fixture, policy)
    print(f"PASS: 24 operation contracts, 2 schema-shaped fixture contracts, {count} invented job intents; zero live limits")
    if args.self_test:
        test_fixture(fixture, policy)
    print("DESIGN ONLY — no queue execution, authenticated grant, source query, real material, or training validated.")


if __name__ == "__main__":
    main()
