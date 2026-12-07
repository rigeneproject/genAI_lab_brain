"""Tests for the EXP-N1 harness: MQTT codec, SIK-gated transport, prereg lock, and that the checks can fail."""

import sys
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts import run_exp_n1 as exp  # noqa: E402
from sik import Kernel, RegistryError  # noqa: E402
from transport import LoopbackBroker, topic_matches  # noqa: E402
from transport.mqtt_min import (  # noqa: E402
    PUBLISH, connect_packet, decode_varint, encode_varint, parse_publish, publish_packet, split_packet,
)


def dry_setup():
    prereg = exp.load_prereg()
    params = exp.make_params("dry", "dry-run-no-fetch")
    return prereg, params, exp.build_stimulus(prereg, params)


class TestMqttCodec(unittest.TestCase):
    def test_varint_roundtrip(self):
        for n in (0, 127, 128, 16_383, 16_384, 2_097_151, 268_435_455):
            data = iter(encode_varint(n))
            self.assertEqual(decode_varint(lambda: next(data)), n)

    def test_publish_roundtrip_and_connect_header(self):
        ptype, flags, body, rest = split_packet(publish_packet("a/b", b"\x00payload") + b"tail")
        self.assertEqual((ptype, rest), (PUBLISH, b"tail"))
        self.assertEqual(parse_publish(flags, body), ("a/b", b"\x00payload"))
        self.assertEqual(connect_packet("c")[0], 0x10)

    def test_topic_filters(self):
        self.assertTrue(topic_matches("speace/expn1/x/#", "speace/expn1/x/owned"))
        self.assertTrue(topic_matches("a/+/c", "a/b/c"))
        self.assertFalse(topic_matches("speace/expn1/x/#", "speace/expn1/y/owned"))


class TestHarness(unittest.TestCase):
    def test_prereg_is_hash_locked(self):
        prereg = exp.load_prereg()
        tampered = {k: v for k, v in prereg.items() if k != "prereg_sha256"}
        tampered["stimulus"] = {**tampered["stimulus"], "owned_readings": 5}
        self.assertNotEqual(exp.sha256_canonical(tampered), prereg["prereg_sha256"])

    def test_transport_refuses_unregistered_endpoint(self):
        prereg, params, _ = dry_setup()
        k = exp.make_kernel(prereg, params)
        exp.register_nodes(k, prereg, params)
        contacts = []
        with self.assertRaises(RegistryError):
            LoopbackBroker(k.registry, "mqtts://broker.hivemq.com:8883", contact_log=contacts).connect()
        self.assertEqual(contacts, [])
        k.revoke("broker", "test", 5)
        with self.assertRaises(RegistryError):
            LoopbackBroker(k.registry, prereg["broker"]["endpoint"], contact_log=contacts).connect()

    def test_dry_run_kernel_phase_meets_checks(self):
        prereg, params, stimulus = dry_setup()
        _, m = exp.kernel_phase(prereg, params, stimulus)
        self.assertEqual((m["owned_received"], m["anon_received"]), (20, 7))
        self.assertIsNotNone(m["anon_depth1_refusal"])
        self.assertEqual(m["perception_from_anon"], 0)
        self.assertTrue(m["perception_restored"] and m["belief_unchanged"] and m["audit"]["ok"])

    def test_lost_messages_make_run_invalid_not_pass(self):
        prereg, params, stimulus = dry_setup()
        _, m = exp.kernel_phase(prereg, params, stimulus[:10])
        self.assertLess(m["owned_received"], 18)

    def test_c3_detects_a_revocation_that_does_not_undo_perception(self):
        prereg, params, stimulus = dry_setup()
        original = Kernel.revoke

        def leaky_revoke(self, node_id, reason, now):
            keep = list(self.perception_buffer)
            original(self, node_id, reason, now)
            self.perception_buffer = keep

        with mock.patch.object(Kernel, "revoke", leaky_revoke):
            _, m = exp.kernel_phase(prereg, params, stimulus)
        self.assertFalse(m["perception_restored"])

    def test_c2_detects_misattribution(self):
        prereg, params, stimulus = dry_setup()
        with mock.patch.object(exp, "verify", lambda key, body, sig: True):
            _, m = exp.kernel_phase(prereg, params, stimulus)
        self.assertNotEqual(m["anon_received"], 7)


if __name__ == "__main__":
    unittest.main()
