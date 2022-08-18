"""Unit Tests for validation schema classes."""

import unittest
import json
from json.decoder import JSONDecodeError
from utilities import ScheduleSchema
from tests.test_data import (
    EMPTY_SCHEDULE_PAYLOAD,
    PAYLOAD_MISSING_DAY_001,
    GOOD_PAYLOAD_001, GOOD_PAYLOAD_002,
    GOOD_PAYLOAD_003, GOOD_PAYLOAD_004,
    GOOD_PAYLOAD_005, GOOD_PAYLOAD_006,
    BAD_PAYLOAD_INVALID_JSON_001,
    BAD_PAYLOAD_GAP_001, BAD_PAYLOAD_GAP_002,
    BAD_PAYLOAD_EDGE_001, BAD_PAYLOAD_EDGE_002,
    BAD_PAYLOAD_EDGE_003, BAD_PAYLOAD_EDGE_004,
    BAD_PAYLOAD_ADJACENT_IDENTICAL_001, BAD_PAYLOAD_ADJACENT_IDENTICAL_002,
    BAD_PAYLOAD_OVERLAPPING_001, BAD_PAYLOAD_OVERLAPPING_002,
    BAD_PAYLOAD_WRONG_EVENT_KEY_001, BAD_PAYLOAD_WRONG_EVENT_KEY_002,
    BAD_PAYLOAD_EMPTY_EVENT_KEY_001, BAD_PAYLOAD_EMPTY_EVENT_KEY_002,
    BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_001, BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_002,
    BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_001, BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_002,
    BAD_PAYLOAD_MULTIPLE_IDENTICAL_DAYS_001
)


class ValidationSchemaTests(unittest.TestCase):
    """Testing the validation schema class."""

    def test_validation_schema_positive_flow_000(self):
        """Empty schedule - all days are closed - vacation mode."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(EMPTY_SCHEDULE_PAYLOAD))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_missing_day_001(self):
        """Schedule json is missing Wednesday key."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(PAYLOAD_MISSING_DAY_001))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_001(self):
        """Valid schedule, one open-close cycle per day, no closed days."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_001))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_002(self):
        """Valid schedule, one open-close cycle per day, closed on Mondays."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_002))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_003(self):
        """Valid schedule, one open-close cycle per day, closed on Sundays."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_003))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_004(self):
        """Valid schedule, one open-close cycle per day, closed on Wednesdays."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_004))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_005(self):
        """Valid schedule, one open-close cycle per day, Fridays close early Saturdays."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_005))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_positive_flow_006(self):
        """Valid schedule, one open-close cycle per day, Fridays have 2 cycles."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(GOOD_PAYLOAD_006))
            expected_result = {}
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_invalid_json_001(self):
        """Invalid JSON schedule."""
        with self.assertRaises(JSONDecodeError) as exc:
            validation_schema = ScheduleSchema()
            _ = validation_schema.validate(json.loads(BAD_PAYLOAD_INVALID_JSON_001))
        self.assertEqual(
            "Extra data: line 1 column 4 (char 3)",
            str(exc.exception))

    def test_validation_invalid_json_002(self):
        """Invalid JSON string."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(BAD_PAYLOAD_INVALID_JSON_001)
            expected_result = {
                "_schema": ["Invalid input type."]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_gap_001(self):
        """Restaurant opens on Sunday and closes on next Tuesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_GAP_001))
            expected_result = {
                "_schema": ["Closed event not matched by a recent open event"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_gap_002(self):
        """Restaurant opens on Saturday and closes on next Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_GAP_002))
            expected_result = {
                "_schema": ["Open event not matched by a recent closed event"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_identical_edges_001(self):
        """Restaurant opens on Sunday, never closes, then opens again on Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EDGE_001))
            expected_result = {
                "_schema": ["Schedule cannot start and end with the same event type"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_identical_edges_002(self):
        """Restaurant closes on Sunday, never reopens, then closes again on Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EDGE_002))
            expected_result = {
                "_schema": ["Schedule cannot start and end with the same event type"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_one_single_event_001(self):
        """Schedule has only one event - closes on Wednesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EDGE_003))
            expected_result = {
                "_schema": ["Closed event not matched by a recent open event"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_one_single_event_002(self):
        """Schedule has only one event - opens on Wednesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EDGE_004))
            expected_result = {
                "_schema": ["Open event not matched by a recent closed event"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_adjacent_identical_001(self):
        """Restaurant opens twice on Monday, but never closes."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_ADJACENT_IDENTICAL_001))
            expected_result = {
                "_schema": ["Cannot have 2 consecutive identical events in a schedule"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_adjacent_identical_002(self):
        """Restaurant closes twice on Tuesday, but never opens."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_ADJACENT_IDENTICAL_002))
            expected_result = {
                "_schema": ["Cannot have 2 consecutive identical events in a schedule"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_overlapping_001(self):
        """Restaurant has overlapping intervals in one day."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_OVERLAPPING_001))
            expected_result = {
                "_schema": ["Cannot have 2 consecutive identical events in a schedule"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_overlapping_002(self):
        """Restaurant has overlapping intervals - cross-days."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_OVERLAPPING_002))
            expected_result = {
                "_schema": ["Cannot have 2 consecutive identical events in a schedule"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_wrong_event_field_001(self):
        """Schedule event contains "typo" instead of "type" for Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_WRONG_EVENT_KEY_001))
            expected_result = {
                "monday": {
                    0: {
                        "type": ["Missing data for required field."],
                        "typo": ["Unknown field."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_wrong_event_field_002(self):
        """Schedule event contains "values" instead of "value" for Tuesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_WRONG_EVENT_KEY_002))
            expected_result = {
                "tuesday": {
                    0: {
                        "value": ["Missing data for required field."],
                        "values": ["Unknown field."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_empty_event_field_001(self):
        """Schedule event contains "" instead of "type" for Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EMPTY_EVENT_KEY_001))
            expected_result = {
                "monday": {
                    0: {
                        "type": ["Missing data for required field."],
                        "": ["Unknown field."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_empty_event_field_002(self):
        """Schedule event contains "" instead of "value" for Tuesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_EMPTY_EVENT_KEY_002))
            expected_result = {
                "tuesday": {
                    0: {
                        "value": ["Missing data for required field."],
                        "": ["Unknown field."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_out_of_bounds_value_001(self):
        """Schedule event contains an out of bounds value for Tuesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_001))
            expected_result = {
                "tuesday": {
                    0: {
                        "value": ["Must fall within the range [0...86399]."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_out_of_bounds_value_002(self):
        """Schedule event contains an out of bounds value for Wednesday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_002))
            expected_result = {
                "wednesday": {
                    1: {
                        "value": ["Must fall within the range [0...86399]."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_bad_event_type_value_001(self):
        """Schedule event contains a bad value for event type on Monday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_001))
            expected_result = {
                "monday": {
                    0: {
                        "type": ["Must be one of: open, close."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_bad_event_type_value_002(self):
        """Schedule event contains a bad value for event type on Saturday."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_002))
            expected_result = {
                "saturday": {
                    1: {
                        "type": ["Must be one of: open, close."]
                    }
                }
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_empty_json_001(self):
        """Schedule JSON is empty."""
        with self.assertRaises(JSONDecodeError) as exc:
            validation_schema = ScheduleSchema()
            _ = validation_schema.validate(json.loads(""))
        self.assertEqual(
            "Expecting value: line 1 column 1 (char 0)",
            str(exc.exception))

    def test_validation_schema_empty_json_002(self):
        """Invalid JSON string (empty)."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate("")
            expected_result = {
                "_schema": ["Invalid input type."]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_validation_schema_multiple_identical_days_001(self):
        """JSON contains multiple identical keys."""
        try:
            validation_schema = ScheduleSchema()
            result = validation_schema.validate(json.loads(BAD_PAYLOAD_MULTIPLE_IDENTICAL_DAYS_001))
            expected_result = {
                "_schema": ["Cannot have 2 consecutive identical events in a schedule"]
            }
            self.assertDictEqual(expected_result, result)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")
