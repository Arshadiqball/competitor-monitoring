import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import competitor_monitoring as m
class CompetitorTests(unittest.TestCase):
    def test_only_the_changed_field_is_listed(self):
        result = m.changes({"price": 10, "product": "Meet", "message": "Fast"}, {"price": 12, "product": "Meet", "message": "Fast"})
        self.assertTrue(result["changed"])
        self.assertEqual(result["diffs"], [{"field": "price", "before": 10, "after": 12}])

    def test_an_identical_snapshot_is_quiet(self):
        same = {"price": 10, "product": "Meet", "message": "Fast"}
        self.assertFalse(m.changes(same, dict(same))["changed"])

    def test_an_empty_snapshot_is_rejected(self):
        with self.assertRaises(ValueError):
            m.changes({}, {"price": 1, "product": "A", "message": "B"})
