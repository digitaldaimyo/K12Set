"""Local G0 trust boundary for invented objects, never a production ACL."""
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .contracts import canonical, digest, require

READ = {"author": "projection", "reviewer": "candidate", "loader": "accepted",
        "mock_evaluator": "withheld", "projector": "truth"}


@dataclass(frozen=True)
class Ref:
    channel: str
    name: str
    revision: int
    sha: str


class Store:
    def __init__(self, root: Path):
        self.root = root / "fixture_only"
        self.root.mkdir(mode=0o700)
        self.index: dict[tuple[str, str], Ref] = {}
        for channel in READ.values():
            (self.root / channel).mkdir(mode=0o700)

    def put(self, channel: str, name: str, revision: int, value: dict) -> Ref:
        """Only inputs can be inserted directly."""
        require(channel in ("truth", "candidate", "withheld"), "reserved channel")
        return self._write(channel, name, revision, value)

    def _write(self, channel: str, name: str, revision: int, value: dict) -> Ref:
        require(channel in READ.values() and re.fullmatch(r"toy[.][a-z0-9_]+", name) is not None
                and type(revision) is int and revision > 0, "invalid fixture reference")
        key = channel, name
        require(key not in self.index or self.index[key].revision < revision, "stale revision")
        obj = ["fixture_only", channel, name, revision, value]
        ref = Ref(channel, name, revision, digest(obj))
        folder = self.root / channel
        require(not self.root.is_symlink() and not folder.is_symlink(), "unsafe store")
        with (folder / ref.sha).open("xb") as out:
            out.write(canonical(obj))
        self.index[key] = ref
        return ref

    def read(self, role: str, ref: Ref) -> dict:
        """Check the role, latest reference and object digest."""
        require(READ.get(role) == ref.channel and self.index.get((ref.channel, ref.name)) == ref,
                "denied fixture reference")
        path = self.root / ref.channel / ref.sha
        require(not any(p.is_symlink() for p in (self.root, path.parent, path))
                and path.is_file() and path.stat().st_size <= 4096, "unsafe object")
        obj = json.loads(path.read_bytes())
        require(digest(obj) == ref.sha, "object mismatch")
        return obj[-1]

    def project(self, truth: Ref) -> Ref:
        """Reveal only the bounded operand."""
        operand = self.read("projector", truth)["n"]
        require(type(operand) is int and 0 <= operand < 8, "invalid operand")
        return self._write("projection", truth.name, truth.revision, {"n": operand})

    def review(self, candidate: Ref, projection: Ref) -> Ref:
        """Bind the arithmetic check to the candidate and projection."""
        require((candidate.name, candidate.revision) == (projection.name, projection.revision),
                "review lineage")
        operand = self.read("author", projection)["n"]
        obj = self.read("reviewer", candidate)
        require(obj == {"text": f"{operand}+1={len([*range(operand), operand])}", "source": asdict(projection)},
                "arithmetic check rejected")
        return self._write("accepted", candidate.name, candidate.revision,
                        {"text": obj["text"], "reviewed": asdict(candidate)})

    def tokens(self, ref: Ref, manifest: frozenset[Ref]) -> list[int]:
        """Encode only manifest members with current review lineage."""
        require(ref in manifest, "outside manifest")
        obj = self.read("loader", ref)
        reviewed = Ref(**obj["reviewed"])
        require(reviewed == self.index.get(("candidate", ref.name))
                and self.index["projection", ref.name].revision == ref.revision
                and self.index["truth", ref.name].revision == ref.revision, "stale QA")
        return [3 + byte for byte in obj["text"].encode("utf8")]


def partition(rows: list[tuple[str, str, set[str]]]) -> None:
    """Each shared lineage edge must preserve channel, hence so must every path."""
    seen = set()
    owners = {}
    for name, channel, families in rows:
        require(name not in seen and channel in ("accepted", "withheld") and bool(families),
                "ambiguous partition")
        seen.add(name)
        for family in families:
            require(bool(family) and owners.setdefault(family, channel) == channel, "family leak")


def score_integer(response: str, expected: int) -> bool:
    """Accept at most three ASCII digits."""
    return bool(re.fullmatch(r"[0-9]{1,3}", response)) and int(response) == expected
