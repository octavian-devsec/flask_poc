"""Unit tests for schedule dictionary-to-human-readable conversion."""

import json
import unittest
from utilities import translate
from tests.test_data import (
    EMPTY_SCHEDULE_PAYLOAD, EMPTY_SCHEDULE_EXPECTED_OUTPUT,
    GOOD_PAYLOAD_001, GOOD_EXPECTED_OUTPUT_001,
    GOOD_PAYLOAD_002, GOOD_EXPECTED_OUTPUT_002,
    GOOD_PAYLOAD_003, GOOD_EXPECTED_OUTPUT_003,
    GOOD_PAYLOAD_004, GOOD_EXPECTED_OUTPUT_004,
    GOOD_PAYLOAD_005, GOOD_EXPECTED_OUTPUT_005,
    GOOD_PAYLOAD_006, GOOD_EXPECTED_OUTPUT_006
)


class TranslateTests(unittest.TestCase):
    """Testing the dictionary-to-string translation functionality."""

    def test_translation_positive_flow_000(self):
        """Valid schedule, full week vacation."""
        try:
            payload = json.loads(EMPTY_SCHEDULE_PAYLOAD)
            result = translate(payload)
            expected_result = EMPTY_SCHEDULE_EXPECTED_OUTPUT
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_001(self):
        """Valid schedule, one open-close cycle per day, no closed days."""
        try:
            payload = json.loads(GOOD_PAYLOAD_001)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_001
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_002(self):
        """Valid schedule, one open-close cycle per day, closed on Mondays."""
        try:
            payload = json.loads(GOOD_PAYLOAD_002)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_002
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_003(self):
        """Valid schedule, one open-close cycle per day, closed on Sundays."""
        try:
            payload = json.loads(GOOD_PAYLOAD_003)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_003
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_004(self):
        """Valid schedule, one open-close cycle per day, closed on Wednesdays."""
        try:
            payload = json.loads(GOOD_PAYLOAD_004)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_004
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_005(self):
        """Valid schedule, one open-close cycle per day, Fridays close early Saturdays."""
        try:
            payload = json.loads(GOOD_PAYLOAD_005)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_005
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_translation_positive_flow_006(self):
        """Valid schedule, one open-close cycle per day, Fridays have 2 cycles."""
        try:
            payload = json.loads(GOOD_PAYLOAD_006)
            result = translate(payload)
            expected_result = GOOD_EXPECTED_OUTPUT_006
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")
