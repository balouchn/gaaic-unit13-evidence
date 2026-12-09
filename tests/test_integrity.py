import copy
import unittest

from tools.integrity_demo import build_chain, verify_chain


class IntegrityChainTests(unittest.TestCase):
    def setUp(self):
        self.events = [
            {"action": "orders.delete", "corr_id": "sample-1"},
            {"action": "database.orders.delete", "corr_id": "sample-1"},
        ]
        self.chain = build_chain(self.events)

    def test_generated_chain_verifies(self):
        self.assertTrue(verify_chain(self.chain))

    def test_event_tampering_is_detected(self):
        tampered = copy.deepcopy(self.chain)
        tampered[0]["event"]["action"] = "orders.read"
        self.assertFalse(verify_chain(tampered))

    def test_reordering_is_detected(self):
        self.assertFalse(verify_chain(list(reversed(self.chain))))


if __name__ == "__main__":
    unittest.main()
