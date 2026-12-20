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
    source = json.loads((repo() / "curriculum/fixtures/experiment/fixture.json").read_bytes())
    f = {k: source[k] for k in ("context_length", "batch_size", "repeat_count",
                                "schedule_seed", "requirements")}
    approved = []
    for n in range(8):
        name = f"toy.{n}"
        truth = store.put("truth", name, 1, {"n": n, "hidden": "CANARY"})
        projection = store.project(truth)
        x = store.read("author", projection)["n"]
        candidate = store.put("candidate", name, 1, {"source": asdict(projection),
                                                   "text": f"{x}+1={x+1}"})
        approved.append(store.review(candidate, projection))
    partition([(r.name, r.channel, {r.name}) for r in approved]
              + [("toy.hidden", "withheld", {"other"})])
    manifest = frozenset(approved)
    f["documents"] = [dict(d, id=r.name, tokens=store.tokens(r, manifest))
                      for d, r in zip(source["documents"], approved, strict=True)]
    return f


def observed(tokens: list[int], width: int) -> dict:
    require(0 < len(tokens) < width, "no truncation")
    n = len(tokens) + 1
    return dict(input_ids=[1, *tokens] + [0]*(width-n), labels=tokens+[2]+[-100]*(width-n),
                attention_mask=[int(i<n) for i in range(width)], position_ids=list(range(width)),
                active_labels=n)


def step(weights: np.ndarray, rows: list[dict], expected: list[str]) -> tuple[np.ndarray, dict]:
    require(bool(rows) and [digest(r) for r in rows] == expected, "delivery mismatch")
    tensors = {k: np.array([r[k] for r in rows], dtype="<i8")
               for k in ("input_ids", "labels", "attention_mask", "position_ids")}
    mask = tensors["attention_mask"].astype(bool)
    x, y = tensors["input_ids"][mask], tensors["labels"][mask]
    logits = weights[x]
    probs = np.exp(logits - logits.max(axis=1, keepdims=True))
    probs /= probs.sum(axis=1, keepdims=True)
    probs[np.arange(len(y)), y] -= 1
    updated = weights.copy()
    np.add.at(updated, x, -RATE * probs / len(y))
    require(bool(np.isfinite(updated).all()) and not np.array_equal(weights, updated), "failed SGD")
    hashes = {k: tensor_hash(v.tobytes(), list(v.shape), "<i8", k + ":1-active/-100-ignore")
              for k, v in tensors.items()}
    return updated, dict(tensors=hashes, active=len(y),
                         weights=tensor_hash(updated.tobytes(), list(updated.shape), "<f8", "bigram"))


def execute(f: dict, schedule: dict, inventory: list[dict], *,
            resume: tuple[Path, str] | None = None,
            checkpoint: tuple[Path, int] | None = None) -> list[dict]:
    """SGD has no momentum. The trusted caller retains the exact checkpoint digest."""
    run_id = digest([f, schedule, inventory, SEED, RATE, "bigram-v1"])
    docs = {d["id"]: d["tokens"] for d in f["documents"]}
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
        require(bool(events) and [e["ids"] for e in events] == schedule["updates"][:len(events)]
                and events[-1]["weights"] == tensor_hash(weights.tobytes(), list(weights.shape),
                                                         "<f8", "bigram"), "invalid cursor")
    for index, batch in enumerate(schedule["updates"][len(events):], len(events)+1):
        rows = [observed(docs[items[i]["document_id"]], f["context_length"]) for i in batch]
        weights, event = step(weights, rows, [items[i]["tensor_sha256"] for i in batch])
        events.append(dict(event, update=index, ids=batch.copy()))
        if checkpoint and index == checkpoint[1]:
            with checkpoint[0].open("xb") as out:
                np.savez(out, weights=weights, events=json.dumps(events), run=run_id)
            break
    return events


def smoke() -> dict:
    ref = reference("experiment_reference")
    with TemporaryDirectory() as tmp:
        f = build(Store(Path(tmp)))
    inventory = ref.inventory(f)
    results = {}
    for arm in ARM_IDS:
        schedule = ref.schedule(f, arm)
        events = execute(f, schedule, inventory)
        delivered = dict(schedule, updates=[e["ids"] for e in events])
        audit = ref.audit(f, delivered)
        active = sum(e["active"] for e in events)
        require(delivered == schedule and active == audit["active_labels"], "audit mismatch")
        results[arm] = dict(updates=len(events), active=active, trace=digest(events),
                            violations=audit["prerequisite_violations"])
    return dict(scope="fixture_only", optimizer="numpy-bigram-sgd", inventory=digest(inventory),
                arms=results)
