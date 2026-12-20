"""Emit unfilled, pinned I01 review rows to stdout from the checkout root."""
import csv
import json
import sys
from pathlib import Path

from k12set.contracts import digest, verify

verify()
registry = json.loads(Path("curriculum/pilot/competency_registry.json").read_bytes())
out = csv.writer(sys.stdout)
out.writerow(["target", "revision", "group", "route", "constituents", "object_sha256",
              "reviewer", "boundary_case", "counterexample", "disposition", "rationale",
              "proposed_revision", "signoff"])
for obj in registry["competencies"]:
    out.writerow([obj["id"], obj["revision"], "", "", "", digest(obj)] + [""]*7)
    for req in registry["requirements"]:
        if req["target_id"] == obj["id"]:
            for group in req["groups"]:
                for route in group["routes"]:
                    out.writerow([obj["id"], obj["revision"], group["id"], route["id"],
                                  " ".join(route["all_of"]), digest(route)] + [""]*7)
