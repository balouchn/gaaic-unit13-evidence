import unittest
import re

from svc.log import (
    REQUIRED_FIELDS,
    corr_id_from_headers,
    propagate_corr_id,
    replay_five_hops,
)


class CorrelationIdTests(unittest.TestCase):
    def test_gateway_accepts_inbound_correlation_id_case_insensitively(self):
        self.assertEqual(
            corr_id_from_headers({"X-Corr-ID": "  incoming-42  "}),
            "incoming-42",
        )

    def test_gateway_generates_id_when_header_is_absent_or_empty(self):
        for headers in ({}, {"x-corr-id": " "}):
            with self.subTest(headers=headers):
                generated = corr_id_from_headers(headers)
                self.assertRegex(generated, re.compile(r"^[0-9a-f]{32}$"))

    def test_outbound_propagation_replaces_case_variant_without_conflict(self):
        outbound = propagate_corr_id(
            {"X-Corr-ID": "stale", "accept": "application/json"},
            "shared-42",
        )
        self.assertEqual(outbound, {
            "accept": "application/json",
            "x-corr-id": "shared-42",
        })

    def test_five_hop_replay_emits_required_fields_with_one_shared_id(self):
        events = list(replay_five_hops("shared-42"))
        self.assertEqual(len(events), 5)
        self.assertTrue(all(set(REQUIRED_FIELDS).issubset(event) for event in events))
        self.assertEqual({event["corr_id"] for event in events}, {"shared-42"})
        self.assertEqual(
            [event["actor"] for event in events],
            ["gateway", "svc-auth", "svc-orders", "svc-payments", "svc-database"],
        )


if __name__ == "__main__":
    unittest.main()
