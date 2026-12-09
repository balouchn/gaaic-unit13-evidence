import unittest

from detection.run_detection import matches, rule_is_supported


class DetectionTests(unittest.TestCase):
    def test_matches_only_service_order_deletes(self):
        self.assertTrue(matches({"action": "orders.delete", "actor": "svc-orders"}))
        self.assertFalse(matches({"action": "orders.read", "actor": "svc-reports"}))
        self.assertFalse(matches({"action": "orders.delete", "actor": "user-42"}))
        self.assertFalse(matches({"action": "orders.delete", "actor": None}))

    def test_rule_must_include_both_required_selectors(self):
        self.assertTrue(rule_is_supported(
            '  action: "orders.delete"\n  actor|startswith: "svc-"\n'
        ))
        self.assertFalse(rule_is_supported(
            '  action: "orders.read"\n  actor|startswith: "svc-"\n'
        ))


if __name__ == "__main__":
    unittest.main()
