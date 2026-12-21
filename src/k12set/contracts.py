"""G0 checkout-relative, immutable P7 references."""
import json
import os
import unicodedata
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from types import ModuleType


def require(ok: bool, reason: str) -> None:
    """Reject a failed invariant even under optimized Python."""
    if not ok:
        raise ValueError(reason)


def canonical(value: object) -> bytes:
    """Encode only finite NFC JSON with deterministic key ordering."""
    def check(item_value: object) -> None:
        """Reject stale leases and recheck dispatch authority."""
        if isinstance(item_value, dict):
            for key, item in item_value.items():
                require(type(key) is str, "non-string key")
                check(item)
        elif isinstance(item_value, list):
            for item in item_value:
                check(item)
        else:
            require(type(item_value) in (str, int, float, bool, type(None)), "non-JSON value")

    check(value)
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False)
    require(unicodedata.is_normalized("NFC", data), "expected NFC")
    return data.encode()


def digest(value: object) -> str:
    """Hash canonical JSON, distinct from raw file bytes."""
    return sha256(canonical(value)).hexdigest()


def file_hash(path: Path) -> str:
    """Hash bytes without text conversion."""
    return sha256(path.read_bytes()).hexdigest()


def tensor_hash(data: bytes, shape: list[int], dtype: str, semantics: str) -> str:
    """Bind the byte layout and mask semantics to the tensor."""
    from math import prod
    widths = {"<i8": 8, "<f8": 8, "|u1": 1}
    require(dtype in widths and all(type(i) is int and i > 0 for i in shape)
            and len(data) == prod(shape) * widths[dtype] and bool(semantics), "tensor layout")
    return digest([dtype, shape, "C", semantics, sha256(data).hexdigest()])


PINS = "b6208c5b67d6aee29c21cf65814c6081e6005ceba39c5c717ac1058bab253c45"
SLOTS = "curriculum/production/production_slot_plan.json"
VECTOR = "curriculum/fixtures/operations/fixture.json"


def repo() -> Path:
    """An explicit root wins. Never silently fall back from an invalid override."""
    override = os.environ.get("K12SET_ROOT")
    if override is not None:
        roots = [Path(override).resolve()]
    else:
        roots = [*Path(__file__).resolve().parents, Path.cwd(), *Path.cwd().parents]
    for root in roots:
        if (root / "g0.sha256").is_file():
            return root
    raise ValueError("set K12SET_ROOT to the checkout containing g0.sha256")


def verify() -> None:
    """Reject any drift from the reviewed checkout manifest."""
    root = repo()
    lock = root / "g0.sha256"
    require(file_hash(lock) == PINS, "unknown manifest version")
    for line in lock.read_text().splitlines():
        expected, name = line.split("  ")
        require(file_hash(root / name) == expected, "stale baseline: " + name)


def reference(name: str) -> ModuleType:
    """Execute only allowlisted, digest-checked planning code."""
    verify()
    require(name in {"validate_operations_spec", "experiment_reference"}, "unknown reference")
    root = repo()
    filename = f"scripts/{name}.py"
    path = root / filename
    source = path.read_bytes()
    pins = (root / "g0.sha256").read_bytes()
    require(sha256(pins).hexdigest() == PINS and
            f"{sha256(source).hexdigest()}  {filename}" in pins.decode().splitlines(),
            "unverified reference")
    module = ModuleType(name)
    module.__file__ = str(path)
    exec(compile(source, str(path), "exec"), module.__dict__)
    return module


@dataclass(frozen=True)
class Node:
    slot: str
    operation: str
    parent: str
    key: str
    blocker: str | None


def check_role(row: dict, pathway: str, evidence: frozenset[str]) -> None:
    """Reject unavailable pathways and unresolved blockers."""
    require(pathway in row["allowed_pathways"], "role shortage")
    dependency = row["blocking_dependency"]
    require(dependency is None or dependency in evidence, "missing prerequisite")


def plan(selected: tuple[tuple[str, str], ...] = ()) -> list[Node]:
    """Planning keys only. A simulated selection must reference the exact terminal node."""
    verify()
    source = json.loads((repo() / SLOTS).read_bytes())
    root = digest([PINS, digest(source)])
    remaining = dict(selected)
    require(len(remaining) == len(selected), "duplicate selection")
    result = []
    seen = set()
    for row in sorted(source["slots"], key=lambda slot_row: slot_row["slot_id"]):
        slot = row["slot_id"]
        require(slot not in seen, "duplicate slot")
        seen.add(slot)
        parent = root
        chain = []
        for operation in ("check_requirement", "check_role", "check_selection"):
            key = digest([parent, row, operation])
            chain.append(Node(slot, operation, parent, key, row["blocking_dependency"]))
            parent = key
        if slot in remaining:
            require(remaining.pop(slot) == parent, "stale selection")
        else:
            result.extend(chain)
    require(not remaining and len(seen) == 1243, "unknown or missing slot")
    return result
