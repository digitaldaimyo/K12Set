"""Expand the approved-design requirement ledger into deterministic empty slots."""
import hashlib
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
LEDGER = "curriculum/pilot/instructional_unit_plan.json"
MATCHES = "curriculum/acquisition/source_to_requirement_plan.json"
OUTPUT = "curriculum/production/production_slot_plan.json"

def read(path):
    return json.loads((ROOT / path).read_text())

def digest(data):
    return hashlib.sha256(data).hexdigest()

def object_digest(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())

def build():
    plan = read(LEDGER)
    matches = {m["requirement_id"]: m for m in read(MATCHES)["matches"]}
    slots = []
    ledger_hash = digest((ROOT / LEDGER).read_bytes())
    for unit in plan["units"]:
        for row in unit["requirements"]:
            match = matches[row["id"]]
            count = row["document_slots"]
            reserved = [[] for _ in range(count)]
            offsets = Counter()
            for route in row["required_route_examples"]:
                group = route["group_id"]
                for _ in range(route["min_slots"]):
                    index = offsets[group]
                    if index >= count:
                        raise ValueError(f"Overallocated route group: {row['id']}/{group}")
                    reserved[index].append({"group_id": group, "route_id": route["route_id"]})
                    offsets[group] += 1
            for index in range(count):
                slots.append({
                    "slot_id": f"{row['id']}.slot.{index+1:03d}",
                    "requirement_id": row["id"], "unit_id": unit["id"],
                    "unit_revision": unit["revision"], "grade": unit["grade"],
                    "role": row["role"], "target_competency_ids": row["target_competency_ids"],
                    "reinforcement_ids": row["planned_reinforcement_ids"],
                    "allowed_pathways": row["candidate_acquisition_pathways"],
                    "validation_profile": row["validation_profile"],
                    "token_envelope_estimate": row["estimated_tokens_per_slot"],
                    "reserved_routes": reserved[index],
                    "blocking_dependency": match["blocking_dependency"],
                    "brief_hash": object_digest(row),
                    "status":"unfilled_design_only"
                })
    return {
        "version":"0.6.0-draft", "status":"design_only_no_material",
        "ledger_sha256":ledger_hash, "acquisition_plan_sha256":digest((ROOT/MATCHES).read_bytes()),
        "summary":{"slots":len(slots),"rows":len(matches),"route_reserved_slots":sum(bool(s["reserved_routes"]) for s in slots),
                   "by_role":dict(Counter(s["role"] for s in slots)),
                   "by_profile":dict(Counter(s["validation_profile"] for s in slots))},
        "slots":slots,
    }

if __name__ == "__main__":
    result = build()
    (ROOT / OUTPUT).write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(result["summary"])
