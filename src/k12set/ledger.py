"""Single fixture campaign. Only the coordinator owns the database and clock."""
import json
import secrets
import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime
from typing import Iterator, Protocol

from .compiler import COMPILED, unpack
from .contracts import repo, PINS, VECTOR, canonical, digest, reference, require, verify

POLICY = "curriculum/operations/operations_policy.json"


class Verifier(Protocol):
    trust_root: str
    def permits(self, grant: dict, intent: dict, now: int) -> bool: ...


class FixtureTrust:
    """Exact test vectors only. Time is seconds into the invented grant window."""
    trust_root = "planning_fixture"

    def __init__(self, manifest: bytes | None = None) -> None:
        verify()
        vector = unpack(manifest) if manifest is not None else json.loads((repo() / VECTOR).read_bytes())
        self.receipt = digest(vector["approval"])
        batch = vector["proposal"].get("batch")
        self.scope = frozenset(digest(job) for job in vector["jobs"]
                               if batch is None or job["job_id"] in batch)

    def permits(self, grant: dict, intent: dict, now: int) -> bool:
        start, end = (datetime.fromisoformat(grant[field]) for field in ("not_before", "expires_at"))
        return (digest(grant) == self.receipt and digest(intent) in self.scope
                and 0 <= now < (end - start).total_seconds())


@dataclass(frozen=True)
class Lease:
    job: str
    fence: int
    capability: str


def fake_provider(intent: dict, parents: list[str]) -> str:
    """Bind a simulated receipt to its job and ordered dependencies."""
    return digest(["fixture_only", "fake-v1", intent["job_id"], parents])


class Ledger:
    def __init__(self, path: str, trust: Verifier | None = None, cap: int = 10,
                 *, manifest: bytes | None = None):
        validator = reference("validate_operations_spec")
        vector = unpack(manifest) if manifest is not None else json.loads((repo() / VECTOR).read_bytes())
        policy = json.loads((repo() / POLICY).read_bytes())
        if manifest is None:
            validator.validate_fixture(vector, policy)
        self.pin = PINS if manifest is None else COMPILED
        self.blocked = frozenset(vector.get("blocked", ()))
        self.transitions = policy["state_transitions"]
        self.grant = vector["approval"]
        self.intents = {j["job_id"]: j for j in vector["jobs"]}
        self.trust = trust
        self.batch = frozenset(vector["proposal"].get("batch", self.intents))
        require(type(cap) is int and 0 <= cap <= 1800, "campaign limit")
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS campaign(
          id INTEGER PRIMARY KEY CHECK(id=1), pins TEXT, cap INTEGER, mode TEXT, tick INTEGER);
        CREATE TABLE IF NOT EXISTS jobs(
          id TEXT PRIMARY KEY, intent BLOB, state TEXT, fence INTEGER DEFAULT 0,
          token TEXT, expiry INTEGER, held INTEGER DEFAULT 0, used INTEGER DEFAULT 0, output TEXT);
        CREATE TABLE IF NOT EXISTS attempts(
          job TEXT, fence INTEGER, started INTEGER, reserved INTEGER, PRIMARY KEY(job,fence));
        CREATE TABLE IF NOT EXISTS events(
          seq INTEGER PRIMARY KEY, tick INTEGER, job TEXT, fence INTEGER, event TEXT, amount INTEGER);
        CREATE TABLE IF NOT EXISTS selections(slot TEXT PRIMARY KEY, job TEXT, output TEXT);
        """)
        with self.transaction():
            self.db.execute("INSERT OR IGNORE INTO campaign VALUES(1,?,?,'active',0)", (self.pin, cap))
            campaign = self.campaign()
            require((campaign["pins"], campaign["cap"]) == (self.pin, cap), "campaign mismatch")
            for key, intent in self.intents.items():
                self.db.execute("INSERT OR IGNORE INTO jobs(id,intent,state) VALUES(?,?,'pending')",
                                (key, canonical(intent)))
                if self.row(key)["state"] == "pending" and key in self.blocked:
                    self.move(key, "blocked")

    @contextmanager
    def transaction(self, now: int | None = None) -> Iterator[None]:
        """Serialize state changes and prevent clock rollback."""
        self.db.execute("BEGIN IMMEDIATE")
        try:
            if now is not None:
                require(type(now) is int and now >= self.campaign()["tick"], "clock rollback")
                self.db.execute("UPDATE campaign SET tick=?", (now,))
            yield
            self.db.commit()
        except BaseException as exc:
            self.db.rollback()
            if isinstance(exc, ValueError) and now is not None:
                # Record denial without copying caller data or committing partial state.
                self.event("", "refused")
            raise

    def campaign(self) -> sqlite3.Row:
        """Read the singleton fixture campaign."""
        return self.db.execute("SELECT * FROM campaign").fetchone()

    def row(self, key: str) -> sqlite3.Row:
        """Match persisted intent bytes to the loaded manifest."""
        record = self.db.execute("SELECT * FROM jobs WHERE id=?", (key,)).fetchone()
        require(record is not None and key in self.intents and
                record["intent"] == canonical(self.intents[key]), "unknown or stale intent")
        return record

    def event(self, key: str, name: str, amount: int = 0) -> None:
        """Append aggregate-safe metadata using the coordinator clock."""
        self.db.execute("INSERT INTO events(tick,job,fence,event,amount) VALUES(?,?,?,?,?)",
                        (self.campaign()["tick"], key, self.row(key)["fence"] if key else 0,
                         name, amount))

    def move(self, key: str, state: str, amount: int = 0) -> None:
        """Fence state transitions against the policy and current attempt."""
        old = self.row(key)
        require(state in self.transitions[old["state"]], "invalid transition")
        changed = self.db.execute("UPDATE jobs SET state=? WHERE id=? AND state=? AND fence=?",
                                  (state, key, old["state"], old["fence"]))
        require(changed.rowcount == 1, "state conflict")
        self.event(key, state, amount)

    def control(self, mode: str) -> None:
        """Stop new work and preserve uncertain in-flight costs."""
        with self.transaction():
            require(mode in ("active", "paused", "revoked", "cancelled") and
                    self.campaign()["mode"] in ("active", "paused"), "invalid control")
            self.db.execute("UPDATE campaign SET mode=?", (mode,))
            self.event("", mode)
            if mode in ("revoked", "cancelled"):
                for key in self.intents:
                    state = self.row(key)["state"]
                    if state == "running":
                        self.move(key, "unknown_effect")
                    elif state in ("leased", "pending", "ready", "retry_wait"):
                        self.settle(key, "cancelled", 0)

    def expected(self, key: str) -> str:
        """Require accepted receipts throughout the dependency chain."""
        parents = []
        for dep in self.intents[key]["dependency_job_ids"]:
            record = self.row(dep)
            require(record["state"] == "succeeded" and record["output"] == self.expected(dep),
                    "missing or stale dependency")
            parents.append(record["output"])
        return fake_provider(self.intents[key], parents)

    def authorize(self, key: str, now: int) -> None:
        """Require active matching authority and complete dependencies."""
        verify()
        self.row(key)
        require(key not in self.blocked, "blocked prerequisite")
        require(self.campaign()["mode"] == "active" and key in self.batch
                and self.grant["artifact_scope"] == "planning_fixture"
                and self.trust is not None
                and getattr(self.trust, "trust_root", None) == self.grant["artifact_scope"]
                and self.trust.permits(self.grant, self.intents[key], now), "dispatch denied")
        self.expected(key)

    def claim(self, key: str, now: int) -> Lease:
        """Reserve worst-case usage and issue a fresh fence atomically."""
        with self.transaction(now):
            self.authorize(key, now)
            record = self.row(key)
            require(record["state"] in ("pending", "retry_wait", "ready") and
                    record["fence"] < self.grant["max_attempts_per_job"], "not claimable")
            # The pinned vector has one grant and only worker_seconds can be nonzero.
            cost = self.intents[key]["requested_resources"]["worker_seconds"]
            used, busy = self.db.execute("SELECT sum(used+held),sum(held>0) FROM jobs").fetchone()
            limit = min(self.campaign()["cap"], self.grant["caps"]["worker_seconds"])
            require(used + cost <= limit and busy < self.grant["max_in_flight"], "quota")
            if record["state"] != "ready":
                self.move(key, "ready")
            lease = Lease(key, record["fence"] + 1, secrets.token_hex(16))
            self.db.execute("UPDATE jobs SET fence=?,token=?,expiry=?,held=? WHERE id=?",
                            (lease.fence, lease.capability, now + cost, cost, key))
            self.db.execute("INSERT INTO attempts VALUES(?,?,?,?)", (key, lease.fence, now, cost))
            self.move(key, "leased", cost)
            return lease

    def check(self, lease: Lease, now: int, state: str) -> None:
        """Reject stale leases and recheck dispatch authority."""
        record = self.row(lease.job)
        require(record["state"] == state and record["token"] == lease.capability
                and record["fence"] == lease.fence and now < record["expiry"], "stale lease")
        self.authorize(lease.job, now)

    def start(self, lease: Lease, now: int) -> None:
        """Record dispatch before running the fake provider."""
        with self.transaction(now):
            self.check(lease, now, "leased")
            self.move(lease.job, "running")

    def settle(self, key: str, state: str, usage: int) -> None:
        """Release the hold and freeze on excess usage."""
        require(type(usage) is int and usage >= 0, "invalid usage")
        if usage > self.row(key)["held"]:
            self.db.execute("UPDATE campaign SET mode='overrun'")
            self.event(key, "overrun", usage)
            state = "quarantined" if self.row(key)["state"] == "running" else "failed"
        self.db.execute("UPDATE jobs SET used=used+?,held=0,token=NULL WHERE id=?", (usage, key))
        self.move(key, state, usage)
        if state == "retry_wait" and self.row(key)["fence"] >= self.grant["max_attempts_per_job"]:
            self.move(key, "failed")

    def finish(self, lease: Lease, now: int, output: str, usage: int) -> None:
        """Accept only the expected receipt on a current lease."""
        with self.transaction(now):
            self.check(lease, now, "running")
            key = lease.job
            state = "succeeded" if output == self.expected(key) else "quarantined"
            self.settle(key, state, usage)
            if self.row(key)["state"] == "succeeded":
                self.db.execute("UPDATE jobs SET output=? WHERE id=?", (output, key))
                job = self.intents[key]
                if job["operation"] == "validate_document":
                    self.db.execute("INSERT INTO selections VALUES(?,?,?)",
                                    (job["target_id"], key, output))

    def recover(self, now: int) -> None:
        """Retry undispatched work and hold ambiguous outcomes."""
        with self.transaction(now):
            for key in self.intents:
                record = self.row(key)
                if record["expiry"] is not None and now >= record["expiry"]:
                    if record["state"] == "leased":
                        self.settle(key, "retry_wait", 0)
                    elif record["state"] == "running":
                        self.move(key, "unknown_effect")

    def reconcile(self, key: str) -> None:
        """No external evidence port in G0. Charge in full and stop."""
        with self.transaction():
            record = self.row(key)
            require(record["state"] == "unknown_effect", "no unresolved attempt")
            self.settle(key, "failed", record["held"])

    def report(self) -> dict:
        """Expose only known states and aggregate counters."""
        with self.transaction():
            totals = dict(self.db.execute("SELECT state,count(*) FROM jobs GROUP BY state"))
            require(totals.keys() <= self.transitions.keys(), "unknown state")
            used, held = self.db.execute("SELECT sum(used),sum(held) FROM jobs").fetchone()
            mode = self.campaign()["mode"]
            require(mode in ("active", "paused", "revoked", "cancelled", "overrun"), "invalid mode")
            return dict(scope="fixture_only", mode=mode, states=totals, simulated_seconds=used, held=held,
                        selections=self.db.execute("SELECT count(*) FROM selections").fetchone()[0])
