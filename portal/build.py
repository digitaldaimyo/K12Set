"""Build only allowlisted public planning and redacted dashboard artifacts."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
PORTAL = ROOT / "portal"


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    if not unicodedata.is_normalized("NFC", data):
        raise ValueError("Non-NFC canonical registry object")
    return hashlib.sha256(data.encode()).hexdigest()


def checkpoint():
    raw = read("portal/checkpoint.json")
    # Explicit fields only. Never copy arbitrary agent logs or private manifests.
    required = {"schema_version", "observed_at", "spec_revision", "source", "fixture",
                "reported_real", "reported_tasks"}
    if set(raw) != required or raw["schema_version"] != 1:
        raise ValueError("Unexpected public checkpoint contract")
    source_keys = {"pr", "head_sha", "state", "title", "evidence_path", "smoke_path"}
    if set(raw["source"]) != source_keys or len(raw["source"]["head_sha"]) != 40:
        raise ValueError("Invalid evidence source")
    source = raw["source"]
    if (not isinstance(source["pr"], int) or source["pr"] < 1
        or any(c not in "0123456789abcdef" for c in source["head_sha"])
        or source["state"] not in {"open","closed","merged"}
        or source["evidence_path"] != "engineering/G0.md"
        or source["smoke_path"] != "engineering/smoke.json"
        or len(source["title"]) > 160):
        raise ValueError("Public evidence source outside allowlist")
    fixture = raw["fixture"]
    count_keys = {"tests_passed","planned_jobs","succeeded_jobs","blocked_jobs","pending_jobs",
                  "slots_blocked_world_evidence","updates_per_arm","active_labels_per_arm"}
    if set(fixture) != count_keys | {"test_seconds","violations"}:
        raise ValueError("Unexpected fixture metrics")
    if any(type(fixture[k]) is not int or fixture[k] < 0 for k in count_keys):
        raise ValueError("Invalid fixture count")
    if type(fixture["test_seconds"]) not in (int,float) or fixture["test_seconds"] < 0:
        raise ValueError("Invalid timing")
    if set(fixture["violations"]) != set("ABCDEF") or any(type(v) is not int or v < 0 for v in fixture["violations"].values()):
        raise ValueError("Invalid fixture schedule counts")
    if sum(fixture[k] for k in ["succeeded_jobs","blocked_jobs","pending_jobs"]) != fixture["planned_jobs"]:
        raise ValueError("Fixture job counts do not reconcile")
    real_keys = {"selected_documents","assessment_items","provider_requests","source_requests","gpu_seconds","spend_usd_micros"}
    if set(raw["reported_real"]) != real_keys or any(type(v) is not int or v < 0 for v in raw["reported_real"].values()):
        raise ValueError("Unexpected real aggregate metrics")
    if any(k not in {f"I{i:02}" for i in range(14)} or v not in {"reported_fixture_complete","review_pending"}
           for k,v in raw["reported_tasks"].items()):
        raise ValueError("Unexpected task report")
    return raw


def review_rows(registry):
    domains = {x["id"]: x["title"] for x in registry["domains"]}
    families = {x["id"]: x for x in registry["families"]}
    comps = {x["id"]: x for x in registry["competencies"]}
    requirements = {x["target_id"]: x["groups"] for x in registry["requirements"]}
    result = []
    for comp in registry["competencies"]:
        base = {"target": comp["id"],"revision": comp["revision"],
                "grade": comp["introduction_grade"],"title": comp["title"],
                "domain": domains[families[comp["primary_family_id"]]["domain_id"]],
                "outcome": comp["outcome"],"conditions": comp["conditions"],
                "evidence": comp["evidence"],"exclusions": comp["exclusions"]}
        result.append(dict(base,kind="competency",group="",route="",constituents=[],
                           object_sha256=digest(comp), rationale="", id=f"{comp['id']}@{comp['revision']}:contract"))
        for g in requirements.get(comp["id"], []):
            for route in g["routes"]:
                result.append(dict(base,kind="route",group=g["id"],route=route["id"],
                                   constituents=[{"id":i,"title":comps[i]["title"],"grade":comps[i]["introduction_grade"]} for i in route["all_of"]],
                                   object_sha256=digest(route),rationale=g["rationale"],
                                   id=f"{comp['id']}@{comp['revision']}:{g['id']}:{route['id']}"))
    if len({r["id"] for r in result}) != len(result):
        raise ValueError("Duplicate review IDs")
    return result


def build(output):
    registry_path = ROOT / "curriculum/pilot/competency_registry.json"
    reg = read(registry_path)
    rows = review_rows(reg)
    handoff = read("curriculum/handoff/implementation_plan.json")
    issues = read("curriculum/handoff/audit_registry.json")["issues"]
    budget = read("curriculum/pilot/material_budget_summary.json")
    assessment = read("curriculum/assessment/assessment_reservation_plan.json")["summary"]
    source = read("curriculum/acquisition/source_item_registry.json")
    state = checkpoint()
    data = {
        "schema_version":1,"registry_sha256":hashlib.sha256(registry_path.read_bytes()).hexdigest(),
        "checkpoint":state,
        "plan":{"competencies":len(reg["competencies"]),"routes":sum(r["kind"]=="route" for r in rows),
                "units":budget["units"],"requirements":budget["requirement_rows"],
                "slots":budget["total"]["slots"],"token_estimate":budget["total"]["target"],
                "roles":[{"role":k,"slots":v["slots"]} for k,v in budget["by_role"].items()],
                "scope":budget["scope_status_counts"],
                "dev_items":assessment["items_by_partition"]["development"],"final_items":assessment["items_by_partition"]["final"],
                "source_items_registered":len(source["items"])},
        "tasks":[{k:t[k] for k in ("id","name","depends_on","authorization_gate","status","acceptance")} for t in handoff["tasks"]],
        "gates":[{"id":g["id"],"status":g["status"]} for g in handoff["gates"]],
        "risks":[{k:r[k] for k in ("id","severity","area","status","gate","operationally_closed","closure_evidence")} for r in issues],
        "reviews":rows
    }
    output.mkdir(parents=True,exist_ok=True)
    # Do not include registry files, logs, templates, arbitrary directories or secrets.
    for name in ("index.html","style.css","app.js"):
        shutil.copyfile(PORTAL/"static"/name, output/name)
    (output/"data.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":"))+"\n",encoding="utf-8")
    (output/".nojekyll").touch()
    print(f"Public portal: {len(rows)} review rows, {data['plan']['slots']} planned slots; fixture report only")


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    build(a.output)
