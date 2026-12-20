"""Actual tiny CPU bigram SGD. Only graph metadata comes from the P6 simulator."""
import json
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from .contracts import repo, file_hash, digest, reference, require, tensor_hash
from .fixture import Store, partition

ARM_IDS = "ABCDEF"
SEED = 13
RATE = 0.01


def build(store: Store) -> dict:
    """Reuse graph metadata with fresh arithmetic strings."""
    source = json.loads((repo() / "curriculum/fixtures/experiment/fixture.json").read_bytes())
    fixture = {field: source[field] for field in ("context_length", "batch_size", "repeat_count",
                                "schedule_seed", "requirements")}
    approved = []
    for index in range(8):
        name = f"toy.{index}"
        truth = store.put("truth", name, 1, {"n": index, "hidden": "CANARY"})
        projection = store.project(truth)
        operand = store.read("author", projection)["n"]
        candidate = store.put("candidate", name, 1, {"source": asdict(projection),
                                                   "text": f"{operand}+1={operand+1}"})
        approved.append(store.review(candidate, projection))
    partition([(row.name, row.channel, {row.name}) for row in approved]
              + [("toy.hidden", "withheld", {"other"})])
    manifest = frozenset(approved)
    fixture["documents"] = [dict(document, id=row.name, tokens=store.tokens(row, manifest))
                      for document, row in zip(source["documents"], approved, strict=True)]
    return fixture


def observed(tokens: list[int], width: int) -> dict:
    """Add BOS and EOS without truncation."""
    require(0 < len(tokens) < width, "no truncation")
    active = len(tokens) + 1
    return dict(input_ids=[1, *tokens] + [0]*(width-active), labels=tokens+[2]+[-100]*(width-active),
                attention_mask=[int(i<active) for i in range(width)], position_ids=list(range(width)),
                active_labels=active)


def step(weights: np.ndarray, rows: list[dict], expected: list[str]) -> tuple[np.ndarray, dict]:
    """Verify delivery before updating a private copy of the weights."""
    require(bool(rows) and [digest(row) for row in rows] == expected, "delivery mismatch")
    tensors = {}
    for field in ("input_ids", "labels", "attention_mask", "position_ids"):
        values = [row[field] for row in rows]
        tensors[field] = np.array(values, dtype="<i8")
    mask = tensors["attention_mask"].astype(bool)
    inputs, labels = tensors["input_ids"][mask], tensors["labels"][mask]
    logits = weights[inputs]
    probs = np.exp(logits - logits.max(axis=1, keepdims=True))
    probs /= probs.sum(axis=1, keepdims=True)
    probs[np.arange(len(labels)), labels] -= 1
    updated = weights.copy()
    np.add.at(updated, inputs, -RATE * probs / len(labels))
    require(bool(np.isfinite(updated).all()) and not np.array_equal(weights, updated), "failed SGD")
    hashes = {field: tensor_hash(tensor.tobytes(), list(tensor.shape), "<i8", field + ":1-active/-100-ignore")
              for field, tensor in tensors.items()}
    return updated, dict(tensors=hashes, active=len(labels),
                         weights=tensor_hash(updated.tobytes(), list(updated.shape), "<f8", "bigram"))


def execute(f: dict, schedule: dict, inventory: list[dict], *,
            resume: tuple[Path, str] | None = None,
            checkpoint: tuple[Path, int] | None = None) -> list[dict]:
    """SGD has no momentum. The trusted caller retains the exact checkpoint digest."""
    run_id = digest([f, schedule, inventory, SEED, RATE, "bigram-v1"])
    fixture = f
    docs = {document["id"]: document["tokens"] for document in fixture["documents"]}
    items = {i["id"]: i for i in inventory}
    weights = np.random.default_rng(SEED).normal(0, .01, (259, 259)).astype("<f8")
    events = []
    if resume:
        path, sha = resume
        require(file_hash(path) == sha, "checkpoint changed")
        with np.load(path, allow_pickle=False) as saved:
            require(str(saved["run"]) == run_id, "wrong run")
            events = json.loads(str(saved["events"]))
            weights = saved["weights"]
        require(bool(events) and [event["ids"] for event in events] == schedule["updates"][:len(events)]
                and events[-1]["weights"] == tensor_hash(weights.tobytes(), list(weights.shape),
                                                         "<f8", "bigram"), "invalid cursor")
    for index, batch in enumerate(schedule["updates"][len(events):], len(events)+1):
        rows = []
        expected = []
        for occurrence_id in batch:
            item = items[occurrence_id]
            tokens = docs[item["document_id"]]
            rows.append(observed(tokens, fixture["context_length"]))
            expected.append(item["tensor_sha256"])
        weights, event = step(weights, rows, expected)
        events.append(dict(event, update=index, ids=batch.copy()))
        if checkpoint and index == checkpoint[1]:
            with checkpoint[0].open("xb") as out:
                np.savez(out, weights=weights, events=json.dumps(events), run=run_id)
            break
    return events


def smoke() -> dict:
    """Audit each observed delivery against one shared inventory."""
    ref = reference("experiment_reference")
    with TemporaryDirectory() as tmp:
        fixture = build(Store(Path(tmp)))
    inventory = ref.inventory(fixture)
    results = {}
    for arm in ARM_IDS:
        schedule = ref.schedule(fixture, arm)
        events = execute(fixture, schedule, inventory)
        delivered = dict(schedule, updates=[event["ids"] for event in events])
        audit = ref.audit(fixture, delivered)
        active = sum(event["active"] for event in events)
        require(delivered == schedule and active == audit["active_labels"], "audit mismatch")
        results[arm] = dict(updates=len(events), active=active, trace=digest(events),
                            violations=audit["prerequisite_violations"])
    return dict(scope="fixture_only", optimizer="numpy-bigram-sgd", inventory=digest(inventory),
                arms=results)
