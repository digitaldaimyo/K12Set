"""Compile check nodes into simulated P8 work. Never emit material jobs."""
import json
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path

from .contracts import PINS, VECTOR, canonical, digest, plan, reference, require

COMPILED = "5bbcadef847be54190c61ce144ce6baa692a1b3a6ac340828cb5d5a12050dac1"
OPERATIONS = {"check_requirement": "compile_plan", "check_role": "prepare_review",
              "check_selection": "report_status"}


def compile_manifest() -> bytes:
    """Return canonical bytes binding all jobs, blockers and the bounded simulation."""
    validator = reference("validate_operations_spec")
    vector = json.loads(Path(VECTOR).read_bytes())
    nodes = plan()
    graph = digest([asdict(node) for node in nodes])
    inputs = dict(artifact_scope="planning_fixture", graph=graph, pins=PINS)
    targets = [dict(target_id="fixture." + node.slot, target_revision=1, channel="fixture")
               for node in nodes[::3]]
    scope = dict(artifact_scope="planning_fixture", targets=targets)
    scope_hash = digest(scope)
    input_hash = digest(inputs)
    jobs = []
    blocked = []
    batch = []
    parents = {}
    for index, node in enumerate(nodes):
        operation = OPERATIONS[node.operation]
        dependencies = [] if operation == "compile_plan" else [parents[node.parent]]
        intent = dict(vector["jobs"][0], **targets[index // 3], operation=operation,
                      input_manifest_sha256=input_hash, target_scope_sha256=scope_hash,
                      dependency_job_ids=dependencies)
        del intent["job_id"]
        job_id = digest(intent)
        intent["job_id"] = job_id
        validator.validate_schema("operation_job_intent", intent)
        jobs.append(intent)
        parents[node.key] = job_id
        if node.blocker:
            blocked.append(job_id)
        elif index < 12 * 3:
            batch.append(job_id)
    proposal = dict(artifact_scope="planning_fixture", scope_manifest_sha256=scope_hash,
                    input_manifest_sha256=input_hash, batch=batch)
    grant = vector["approval"]
    grant.update(grant_id="fixture.plan.batch", campaign_id="fixture.plan",
                 proposal_sha256=digest(proposal), scope_manifest_sha256=scope_hash,
                 allowed_operations=sorted(OPERATIONS.values()))
    grant["caps"]["worker_seconds"] = 2 * len(batch)
    validator.validate_schema("operation_approval_envelope", grant)
    return canonical(dict(input_manifest=inputs, scope_manifest=scope, proposal=proposal,
                          approval=grant, jobs=jobs, blocked=blocked))


def unpack(manifest: bytes) -> dict:
    """Accept only the reviewed compiler output, even if a caller rekeys mutations."""
    require(type(manifest) is bytes and sha256(manifest).hexdigest() == COMPILED,
            "unrecognized fixture manifest")
    return json.loads(manifest)
