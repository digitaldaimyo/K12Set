import json
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace

from k12set.__main__ import run
from k12set.contracts import repo, VECTOR, SLOTS, check_role, digest, plan, tensor_hash
from k12set.ledger import FixtureTrust, Ledger


class Control(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = tmp.name + "/fixture.db"
        self.l = self.open()
        self.a, self.b, self.c, self.d = self.l.intents

    def open(self):
        ledger = Ledger(self.path, FixtureTrust())
        self.addCleanup(ledger.db.close)
        return ledger

    def complete(self, key, output=None, usage=1):
        token = self.l.claim(key, 0)
        self.l.start(token, 0)
        self.l.finish(token, 1, output or self.l.expected(key), usage)
        return token

    def test_vectors(self):
        v = json.loads((repo() / VECTOR).read_bytes())
        self.assertEqual(digest(v["scope_manifest"]), v["approval"]["scope_manifest_sha256"])
        for x in (float("nan"), "e\u0301", {1: 2}):
            self.assertRaises(ValueError, digest, x)
        self.assertNotEqual(tensor_hash(b"12", [2], "|u1", "mask"),
                            tensor_hash(b"12", [1, 2], "|u1", "mask"))
        for job in v["jobs"]:
            key = job.pop("job_id")
            self.assertEqual(key, digest(job))

    def test_role_shortage(self):
        slots = json.loads((repo() / SLOTS).read_bytes())["slots"]
        reading = next(s for s in slots if s["role"] == "contextual_reading")
        self.assertRaises(ValueError, check_role, reading, "original_authored", frozenset())
        blocked = next(s for s in slots if s["blocking_dependency"])
        self.assertRaises(ValueError, check_role, blocked, blocked["allowed_pathways"][0], frozenset())

    def test_expired_commit(self):
        token = self.l.claim(self.a, 86399)
        self.l.start(token, 86399)
        self.assertRaisesRegex(ValueError, "dispatch denied", self.l.finish,
                               token, 86400, self.l.expected(self.a), 1)
        self.l.recover(86401)
        self.assertEqual(self.l.report()["held"], 2)

    def test_plan(self):
        nodes = plan()
        self.assertEqual(nodes, plan())
        self.assertEqual(len(set(n.key for n in nodes)), 3729)
        entry = nodes[2].slot, nodes[2].key
        self.assertEqual(plan((entry,)), nodes[3:])
        self.assertRaises(ValueError, plan, (entry, entry))
        self.assertRaises(ValueError, plan, ((entry[0], "stale"),))

    def test_idempotent(self):
        for i, key in enumerate(self.l.intents):
            lease = self.l.claim(key, i)
            self.l.start(lease, i)
            out = self.l.expected(key)
            self.l.finish(lease, i+1, out, 1)
            self.assertRaises(ValueError, self.l.finish, lease, i+1, out, 1)
        self.assertEqual(self.open().report()["states"], {"succeeded": 4})
        self.assertEqual(run("status", self.path)["selections"], 1)
        self.assertRaises(ValueError, self.l.claim, self.a, 4)

    def test_lineage(self):
        self.assertRaises(ValueError, self.l.claim, self.b, 0)
        self.complete(self.a)
        self.l.db.execute("UPDATE jobs SET output='stale' WHERE id=?", (self.a,))
        self.assertRaises(ValueError, self.l.claim, self.b, 1)
        self.l.intents[self.a]["target_revision"] += 1
        self.assertRaises(ValueError, self.l.row, self.a)

    def test_failed(self):
        self.complete(self.a, "SECRET")
        self.assertRaises(ValueError, self.l.claim, self.b, 1)
        self.assertNotIn("SECRET", str(self.l.report()))
        self.assertEqual(self.l.report()["states"]["quarantined"], 1)

    def test_restart(self):
        lease = self.l.claim(self.a, 0)
        new = self.open()
        new.recover(2)
        token = new.claim(self.a, 2)
        self.assertRaises(ValueError, new.start, lease, 2)
        self.assertRaises(ValueError, new.start, replace(token, capability="bad"), 2)
        new.start(token, 2)
        new.recover(4)
        self.assertEqual(self.open().report()["held"], 2)
        self.assertRaises(ValueError, new.claim, self.a, 4)
        new.reconcile(self.a)
        self.assertEqual(new.report()["simulated_seconds"], 2)
        self.assertRaises(ValueError, new.reconcile, self.a)

    def test_retry_bound(self):
        for i in (0, 2, 4):
            self.l.claim(self.a, i)
            self.l.recover(i+2)
        self.assertRaises(ValueError, self.l.claim, self.a, 6)
        self.assertEqual(self.l.report()["states"]["failed"], 1)

    def test_race(self):
        path = self.path + ".race"
        def claim(_):
            ledger = Ledger(path, FixtureTrust(), cap=2)
            try:
                ledger.claim(self.a, 0)
                return 1
            except ValueError:
                return 0
            finally:
                ledger.db.close()
        with ThreadPoolExecutor(2) as pool:
            self.assertEqual(sum(pool.map(claim, range(2))), 1)
        l = Ledger(path, FixtureTrust(), cap=2)
        self.addCleanup(l.db.close)
        self.assertEqual(l.report()["held"], 2)
        l.recover(2)
        t = l.claim(self.a, 2)
        l.start(t, 2)
        l.finish(t, 3, l.expected(self.a), 1)
        self.assertRaisesRegex(ValueError, "quota", l.claim, self.b, 3)

    def test_overrun(self):
        self.complete(self.a, usage=3)
        self.assertEqual(self.l.report()["simulated_seconds"], 3)
        self.assertRaises(ValueError, self.l.control, "active")

    def test_auth(self):
        self.assertRaises(ValueError, self.l.claim, self.a, 86400)
        self.l.trust = None
        self.assertRaises(ValueError, self.l.claim, self.a, 0)
        self.l.trust = FixtureTrust()
        for field, value in (("artifact_scope", "live"), ("channel", "final"),
                             ("policy_sha256", "0"*64), ("target_revision", 2)):
            job = dict(self.l.intents[self.a], **{field:value})
            self.assertFalse(self.l.trust.permits(self.l.grant, job, 0))
        self.l.control("paused")
        self.assertRaises(ValueError, self.l.claim, self.a, 0)
        self.l.control("active")
        token = self.l.claim(self.a, 0)
        self.l.start(token, 0)
        self.open().control("revoked")
        self.assertRaises(ValueError, self.l.finish, token, 1, self.l.expected(self.a), 1)
        self.assertEqual(self.l.report()["held"], 2)

    def test_cancel(self):
        self.l.claim(self.a, 0)
        self.l.control("cancelled")
        self.assertEqual(self.l.report()["states"], {"cancelled":4})

    def test_denials_without_clock(self):
        self.l.control("cancelled")
        self.assertRaises(ValueError, self.l.control, "active")
        self.assertRaises(ValueError, self.l.reconcile, "CANARY")
        self.assertRaises(ValueError, self.l.claim, self.a, 1)
        rows = self.l.db.execute("SELECT job, event FROM events WHERE event='refused'")
        self.assertEqual([tuple(row) for row in rows], [("", "refused")]*3)
        self.assertEqual(self.l.campaign()["mode"], "cancelled")
