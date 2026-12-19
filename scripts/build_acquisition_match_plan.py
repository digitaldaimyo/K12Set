"""Build a deterministic discovery plan, never download or approve material."""
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
def read(path):
    return json.loads((ROOT / path).read_text())
def write(path, value):
    (ROOT / path).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")

def build():
    catalog = read("curriculum/acquisition/source_catalog.json")
    plan = read("curriculum/pilot/instructional_unit_plan.json")
    rows = []
    for u in plan["units"]:
        grade = u["grade"]
        domain = u["primary_domain_id"].split(".")[-1]
        domains = [domain] + [d.split(".")[-1] for d in u["participating_domain_ids"]]
        for r in u["requirements"]:
            allowed = r["candidate_acquisition_pathways"]
            auth = set(allowed) & {"authentic_educational", "authentic_general"}
            # Domain preference is discovery ranking only, never evidence of passage fit.
            candidates = []
            for s in catalog["sources"]:
                if (s["pool"] != "core_screening_candidate" or
                    not auth.intersection(s["candidate_pathways"]) or
                    not s["grade_min"] <= grade <= s["grade_max"] or
                    not set(domains).intersection(s["domains"])):
                    continue
                score = (4 if domain in s["preferred_domains"] else 0) + (2 if domain in s["domains"] else 0)
                if grade <= 3 and s["id"] in ("src.storyweaver", "src.african_storybook", "src.im_2019_2021"):
                    score += 2
                if "water" in u["id"] and s["id"] in ("src.usgs_water", "src.noaa_education"):
                    score += 3
                candidates.append((score, s["id"]))
            candidates.sort(key=lambda item: (-item[0], item[1]))
            source_ids = [sid for _, sid in candidates[:5]]
            controlled = r["role"] == "controlled_application"
            rows.append({
                "requirement_id":r["id"], "unit_id":u["id"], "grade":grade,
                "role":r["role"], "document_slots":r["document_slots"],
                "target_competency_ids":r["target_competency_ids"],
                "planned_reinforcement_ids":r["planned_reinforcement_ids"],
                "preferred_pathways":allowed,
                "candidate_source_ids":source_ids,
                "minimum_independent_families_target":2 if r["role"] == "contextual_reading" else 0,
                "discovery_terms":r["context_targets"],
                "material_brief":r["material_brief"],
                "required_route_examples":r["required_route_examples"],
                "validation_profile":r["validation_profile"],
                "search_budget":{"query_attempts":3,"source_families":2,"metadata_minutes":15} if auth else None,
                "fallback_policy":"gap_only" if r["role"] == "contextual_reading" else "allowed_pathways_only",
                "blocking_dependency":"approved_controlled_world_truth_and_reveal_manifest" if controlled else None,
                "status":"discovery_plan_only",
                "approved_item_ids":[],
            })
    preference = Counter()
    role = Counter()
    for row in rows:
        preference[row["preferred_pathways"][0]] += row["document_slots"]
        role[row["role"]] += row["document_slots"]
    return {"plan_version":"0.5.0-draft","status":"candidate_matching_only",
            "unit_plan_path":"curriculum/pilot/instructional_unit_plan.json",
            "source_catalog_path":"curriculum/acquisition/source_catalog.json",
            "summary":{"requirement_rows":len(rows),"document_slots":sum(role.values()),
                       "slots_by_role":dict(role),"slots_by_initial_preference":dict(preference),
                       "contextual_rows_with_two_discovery_families":sum(r["role"] == "contextual_reading" and len(r["candidate_source_ids"]) >= 2 for r in rows),
                       "approved_items":0},
            "matches":rows}
if __name__ == "__main__":
    write("curriculum/acquisition/source_to_requirement_plan.json", build())
