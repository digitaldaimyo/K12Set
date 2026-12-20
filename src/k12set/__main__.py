import argparse
import json
import sqlite3
from dataclasses import asdict
from pathlib import Path

from .compiler import COMPILED, compile_manifest, unpack
from .contracts import PINS, digest, plan
from .ledger import FixtureTrust, Ledger


def run(command: str, path: str | None = None) -> dict:
    """Keep execution in memory and inspect saved ledgers read-only."""
    if path and command != "status":
        raise ValueError("only status accepts a fixture database")
    if command == "plan":
        nodes = plan()
        return dict(scope="planning_only", slots=len(nodes)//3, nodes=len(nodes),
                    blocked_slots=sum(bool(node.blocker) for node in nodes[2::3]),
                    graph=digest([asdict(node) for node in nodes]))
    if command == "smoke":
        from .smoke import smoke
        return smoke()
    if path and not Path(path).is_file():
        raise ValueError("missing fixture database")
    manifest = compile_manifest() if command == "dry-run" else None
    ledger = Ledger(":memory:", FixtureTrust(manifest), cap=60 if manifest else 10,
                    manifest=manifest)
    try:
        if command == "validate":
            return dict(verified=PINS, intents=len(ledger.intents))
        if path:
            source = sqlite3.connect(Path(path).resolve().as_uri()+"?mode=ro", uri=True)
            try:
                source.backup(ledger.db)
            finally:
                source.close()
            pin = ledger.campaign()["pins"]
            if pin == COMPILED:
                vector = unpack(compile_manifest())
                ledger.intents = {job["job_id"]: job for job in vector["jobs"]}
            elif pin != PINS:
                raise ValueError("unknown campaign")
            if ledger.db.execute("SELECT count(*) FROM jobs").fetchone()[0] != len(ledger.intents):
                raise ValueError("unexpected jobs")
            for key in ledger.intents:
                ledger.row(key)
        if manifest:
            for now, key in enumerate(unpack(manifest)["proposal"]["batch"]):
                lease = ledger.claim(key, now)
                ledger.start(lease, now)
                ledger.finish(lease, now+1, ledger.expected(key), 1)
            return dict(ledger.report(), manifest=COMPILED)
        return ledger.report()
    finally:
        ledger.db.close()


def main() -> None:
    """Dispatch one offline command and print aggregate JSON."""
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["validate", "plan", "status", "dry-run", "smoke"])
    parser.add_argument("--db")
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.command, args.db), sort_keys=True))
    except (OSError, ValueError, sqlite3.Error, TypeError) as exc:
        parser.error(str(exc) if isinstance(exc, ValueError) else "check checkout and fixture ledger")


if __name__ == "__main__":
    main()
