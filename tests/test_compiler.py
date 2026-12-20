import json
import unittest
from hashlib import sha256

from k12set.compiler import COMPILED, compile_manifest
from k12set.contracts import canonical, digest
from k12set.ledger import FixtureTrust, Ledger


class Compilation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = compile_manifest()

    def test_rebuild(self):
        self.assertEqual(self.data, compile_manifest())
        self.assertEqual(sha256(self.data).hexdigest(), COMPILED)
        vector = json.loads(self.data)
        self.assertEqual(len(vector["jobs"]), 3729)
        inputs = digest(vector["input_manifest"])
        scope = digest(vector["scope_manifest"])
        for job in vector["jobs"]:
            key = job.pop("job_id")
            self.assertEqual(key, digest(job))
            self.assertEqual(job["input_manifest_sha256"], inputs)
            self.assertEqual(job["target_scope_sha256"], scope)
            self.assertEqual(job["channel"], "fixture")
            self.assertEqual(job["artifact_scope"], "planning_fixture")
        vector["blocked"] = []
        self.assertRaises(ValueError, Ledger, ":memory:", manifest=canonical(vector))

    def test_batch(self):
        ledger = Ledger(":memory:", FixtureTrust(self.data), cap=60, manifest=self.data)
        self.addCleanup(ledger.db.close)
        self.assertRaises(ValueError, ledger.claim, next(iter(ledger.blocked)), 0)
        self.assertRaises(ValueError, ledger.claim, list(ledger.intents)[36], 0)
        for tick, key in enumerate(json.loads(self.data)["proposal"]["batch"]):
            lease = ledger.claim(key, tick)
            ledger.start(lease, tick)
            ledger.finish(lease, tick+1, ledger.expected(key), 1)
        self.assertEqual(ledger.report()["states"], {"succeeded":30, "blocked":468, "pending":3231})
        self.assertEqual(ledger.db.execute("SELECT count(*) FROM attempts").fetchone()[0], 30)
