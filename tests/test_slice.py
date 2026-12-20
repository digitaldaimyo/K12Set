import tempfile
import unittest
from dataclasses import asdict, replace
from pathlib import Path

import numpy as np

from k12set.contracts import digest, reference, file_hash
from k12set.fixture import Store, partition, score_integer
from k12set.smoke import build, execute, observed, smoke, step


class Slice(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.store = Store(self.root)
        self.truth = self.store.put("truth", "toy.x", 1, {"n": 2, "hidden": "CANARY"})
        self.view = self.store.project(self.truth)

    def candidate(self, text):
        return self.store.put("candidate", "toy.x", 1, {"text": text, "source": asdict(self.view)})

    def test_canary(self):
        hidden = self.store.put("withheld", "toy.y", 1, {"text": "CANARY"})
        self.assertEqual(self.store.read("author", self.view), {"n": 2})
        for role in ("loader", "author", "final", "unknown"):
            for ref in (hidden, self.truth, replace(hidden, channel="accepted")):
                self.assertRaises(ValueError, self.store.read, role, ref)
        for channel in ("accepted", "projection", "live", "../"):
            self.assertRaises(ValueError, self.store.put, channel, "toy.x", 1, {})
        self.assertRaises(ValueError, self.store.put, "truth", "../x", 1, {})

    def test_arithmetic_check(self):
        self.assertRaises(ValueError, self.store.review, self.candidate("2+1=4"), self.view)
        self.assertTrue(score_integer("003", 3))
        for bad in ("", "3?", "4", "3.0", "3\n", "3 or 4"):
            self.assertFalse(score_integer(bad, 3))

    def test_revision(self):
        candidate = self.candidate("2+1=3")
        ref = self.store.review(candidate, self.view)
        self.assertRaises(ValueError, self.store.tokens, ref, frozenset())
        self.assertRaises(ValueError, self.store.read, "loader", replace(ref, sha="bad"))
        self.assertRaises(ValueError, self.candidate, "2+1=3")
        self.store.put("candidate", "toy.x", 2, {})
        self.assertRaises(ValueError, self.store.tokens, ref, frozenset([ref]))

    def test_partition(self):
        rows = [("a", "accepted", {"x"}), ("b", "withheld", {"y"})]
        partition(rows)
        for extra in (("a", "accepted", {"z"}), ("c", "accepted", {"x", "y"})):
            self.assertRaises(ValueError, partition, rows+[extra])

    def test_blocked_route(self):
        ref = reference("experiment_reference")
        f = build(Store(self.root / "fixture_only"))
        for d in f["documents"]:
            d["demands"] = ["unreachable"]
        self.assertRaises(ValueError, ref.schedule, f, "F")

    def test_delivery_and_retry(self):
        weights = np.zeros((259, 259))
        row = observed([5], 3)
        expected = [digest(row)]
        baseline, trace = step(weights, [row], expected)
        self.assertRaises(ValueError, step, weights, [], [])
        for bad in (dict(row, labels=[5, -100, -100]), dict(row, labels=[5]),
                    dict(row, attention_mask=[]), dict(row, input_ids=[5])):
            self.assertRaises(ValueError, step, weights, [bad], expected)
        self.assertRaises(ValueError, observed, [3, 4, 5], 3)
        self.assertFalse(weights.any())
        retried, log = step(weights, [row], expected)
        np.testing.assert_array_equal(retried, baseline)
        self.assertEqual(trace, log)

    def test_checkpoint(self):
        ref = reference("experiment_reference")
        f = build(Store(self.root / "fixture_only"))
        arm = ref.schedule(f, "F")
        inventory = ref.inventory(f)
        path = self.root / "cpu.npz"
        partial = execute(f, arm, inventory, checkpoint=(path, 17))
        self.assertEqual(len(partial), 17)
        cursor = path, file_hash(path)
        self.assertEqual(execute(f, arm, inventory), execute(f, arm, inventory, resume=cursor))
        self.assertRaises(ValueError, execute, f, ref.schedule(f, "D"), inventory, resume=cursor)
        path.write_bytes(b"bad")
        self.assertRaises(ValueError, execute, f, arm, inventory, resume=cursor)

    def test_observed(self):
        result = smoke()
        self.assertEqual(result, smoke())
        arms = result["arms"]
        self.assertEqual(set(arms), set("ABCDEF"))
        self.assertEqual(arms["F"]["violations"], 0)
        self.assertEqual({(a["active"], a["updates"]) for a in arms.values()}, {(768, 64)})
