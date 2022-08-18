"""Functional tests module."""

import unittest
import json
from json.decoder import JSONDecodeError
import hours
from utilities import BAD_REQUEST, OK, METHOD_NOT_ALLOWED
from tests.test_data import (
    EMPTY_SCHEDULE_PAYLOAD, EMPTY_SCHEDULE_EXPECTED_OUTPUT,
    GOOD_PAYLOAD_001, GOOD_EXPECTED_OUTPUT_001,
    GOOD_PAYLOAD_002, GOOD_EXPECTED_OUTPUT_002,
    GOOD_PAYLOAD_003, GOOD_EXPECTED_OUTPUT_003,
    GOOD_PAYLOAD_004, GOOD_EXPECTED_OUTPUT_004,
    GOOD_PAYLOAD_005, GOOD_EXPECTED_OUTPUT_005,
    GOOD_PAYLOAD_006, GOOD_EXPECTED_OUTPUT_006,
    BAD_PAYLOAD_INVALID_JSON_001,
    BAD_PAYLOAD_GAP_001, BAD_PAYLOAD_GAP_002,
    BAD_PAYLOAD_EDGE_001, BAD_PAYLOAD_EDGE_002,
    BAD_PAYLOAD_EDGE_003, BAD_PAYLOAD_EDGE_004,
    BAD_PAYLOAD_ADJACENT_IDENTICAL_001, BAD_PAYLOAD_ADJACENT_IDENTICAL_002,
    BAD_PAYLOAD_OVERLAPPING_001, BAD_PAYLOAD_OVERLAPPING_002,
    PAYLOAD_MISSING_DAY_001, GOOD_EXPECTED_OUTPUT_MISSING_DAY_001,
    BAD_PAYLOAD_WRONG_EVENT_KEY_001, BAD_PAYLOAD_WRONG_EVENT_KEY_002,
    BAD_PAYLOAD_EMPTY_EVENT_KEY_001, BAD_PAYLOAD_EMPTY_EVENT_KEY_002,
    BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_001, BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_002,
    BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_001, BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_002,
    BAD_PAYLOAD_MULTIPLE_IDENTICAL_DAYS_001,
    OPEN_SUNDAY_CLOSE_MONDAY_PAYLOAD, OPEN_SUNDAY_CLOSE_MONDAY_EXPECTED_OUTPUT
)


class TestAppEndpoints(unittest.TestCase):
    """POST request: Functional tests for app endpoints."""

    @classmethod
    def setUpClass(cls):
        """Set up the test client."""
        cls._app = hours.create_app()
        cls._app.debug = False
        cls._client = cls._app.test_client()

    def test_hours_post_valid_input_000(self):
        """POST request: Empty schedule - all days are closed - vacation mode."""
        try:
            input_data = json.loads(EMPTY_SCHEDULE_PAYLOAD)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, EMPTY_SCHEDULE_EXPECTED_OUTPUT),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_positive_flow_opens_sunday_closes_monday(self):
        """POST request: opens on Sunday, closes on Monday."""
        try:
            input_data = json.loads(OPEN_SUNDAY_CLOSE_MONDAY_PAYLOAD)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, OPEN_SUNDAY_CLOSE_MONDAY_EXPECTED_OUTPUT),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_positive_flow_missing_day_001(self):
        """POST request: Schedule json is missing Wednesday key."""
        try:
            input_data = json.loads(PAYLOAD_MISSING_DAY_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_MISSING_DAY_001),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_001(self):
        """POST request: Valid schedule, 1 open-close cycle / day, no closed days."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_001),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_002(self):
        """POST request: Valid schedule, 1 open-close cycle / day, closed on Mondays."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_002),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_003(self):
        """POST request: Valid schedule, 1 open-close cycle / day, closed on Sundays."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_003)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_003),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_004(self):
        """POST request: Valid schedule, 1 open-close cycle / day, closed on Wednesdays."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_004)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_004),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_005(self):
        """POST request: Valid schedule, 1 open-close cycle / day, Fridays close on Saturdays."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_005)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_005),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_valid_input_006(self):
        """POST request: Valid schedule, 1 open-close cycle / day, Fridays have 2 cycles."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_006)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertTupleEqual(
                (OK, GOOD_EXPECTED_OUTPUT_006),
                (response.status_code, decoded_response))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_invalid_json_001(self):
        """POST request: Invalid JSON schedule."""
        with self.assertRaises(JSONDecodeError) as exc:
            input_data = json.loads(BAD_PAYLOAD_INVALID_JSON_001)
            _ = self._client.post("/hours", json=input_data)
        self.assertEqual(
            "Extra data: line 1 column 4 (char 3)",
            str(exc.exception))

    def test_hours_post_invalid_json_002(self):
        """POST request: Invalid JSON string."""
        try:
            response = self._client.post("/hours", json=BAD_PAYLOAD_INVALID_JSON_001)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Invalid input type",
                decoded_response
            )
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_gap_001(self):
        """POST request: Restaurant opens on Sunday and closes on next Tuesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_GAP_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Closed event not matched by a recent open event",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_gap_002(self):
        """POST request: Restaurant opens on Saturday and closes on next Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_GAP_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Open event not matched by a recent closed event",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_identical_edges_001(self):
        """POST request: Restaurant opens on Sunday, never closes, then opens again on Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EDGE_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Schedule cannot start and end with the same event type",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_identical_edges_002(self):
        """POST request: Restaurant closes on Sunday, never reopens, then closes again on Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EDGE_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Schedule cannot start and end with the same event type",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_one_single_event_001(self):
        """POST request: Schedule has only one event - closes on Wednesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EDGE_003)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Closed event not matched by a recent open event",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_one_single_event_002(self):
        """POST request: Schedule has only one event - opens on Wednesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EDGE_004)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Open event not matched by a recent closed event",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_adjacent_identical_001(self):
        """POST request: Restaurant opens twice on Monday, but never closes."""
        try:
            input_data = json.loads(BAD_PAYLOAD_ADJACENT_IDENTICAL_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Cannot have 2 consecutive identical events in a schedule",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_adjacent_identical_002(self):
        """POST request: Restaurant closes twice on Tuesday, but never opens."""
        try:
            input_data = json.loads(BAD_PAYLOAD_ADJACENT_IDENTICAL_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Cannot have 2 consecutive identical events in a schedule",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_overlapping_001(self):
        """POST request: Restaurant has overlapping intervals in one day."""
        try:
            input_data = json.loads(BAD_PAYLOAD_OVERLAPPING_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Cannot have 2 consecutive identical events in a schedule",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_overlapping_002(self):
        """POST request: Restaurant has overlapping intervals - cross-days."""
        try:
            input_data = json.loads(BAD_PAYLOAD_OVERLAPPING_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Cannot have 2 consecutive identical events in a schedule",
                decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_wrong_event_field_001(self):
        """POST request: Schedule event contains "typo" instead of "type" for Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_WRONG_EVENT_KEY_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Missing data for required field.", "monday", "typo", "Unknown field"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_wrong_event_field_002(self):
        """POST request: Schedule event contains "values" instead of "value" for Tuesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_WRONG_EVENT_KEY_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Missing data for required field.", "tuesday", "values", "Unknown field"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_empty_event_field_001(self):
        """POST request: Schedule event contains "" instead of "type" for Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EMPTY_EVENT_KEY_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Missing data for required field.", "monday", "Unknown field"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_empty_event_field_002(self):
        """POST request: Schedule event contains "" instead of "value" for Tuesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_EMPTY_EVENT_KEY_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Missing data for required field.", "tuesday", "Unknown field"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_out_of_bounds_value_001(self):
        """POST request: Schedule event contains an out of bounds value for Tuesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Must fall within the range [0...86399].",
                 "value",
                 "tuesday"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_out_of_bounds_value_002(self):
        """POST request: Schedule event contains an out of bounds value for Wednesday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Must fall within the range [0...86399].",
                 "value",
                 "wednesday"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_bad_event_type_value_001(self):
        """POST request: Schedule event contains a bad value for event type on Monday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Must be one of: open, close.",
                 "type",
                 "monday"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_bad_event_type_value_002(self):
        """POST request: Schedule event contains a bad value for event type on Saturday."""
        try:
            input_data = json.loads(BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_002)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertTrue(all(x in decoded_response for x in
                ["Must be one of: open, close.",
                 "type",
                 "saturday"]))
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_empty_json_001(self):
        """POST request: Schedule JSON is empty."""
        with self.assertRaises(JSONDecodeError) as exc:
            input_data = json.loads("")
            _ = self._client.post("/hours", json=input_data)
        self.assertEqual(
            "Expecting value: line 1 column 1 (char 0)",
            str(exc.exception))

    def test_hours_post_empty_json_002(self):
        """POST request: Invalid JSON string (empty)."""
        try:
            response = self._client.post("/hours", json="")
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Invalid input type",
                decoded_response
            )
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_empty_json_multiple_identical_days_001(self):
        """POST request: JSON contains multiple identical keys."""
        try:
            input_data = json.loads(BAD_PAYLOAD_MULTIPLE_IDENTICAL_DAYS_001)
            response = self._client.post("/hours", json=input_data)
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            self.assertIn(
                "Cannot have 2 consecutive identical events in a schedule",
                decoded_response
            )
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_post_wrong_headers(self):
        """POST request: hours endpoint, valid JSON, bad header."""
        try:
            input_data = json.loads(GOOD_PAYLOAD_001)
            response = self._client.post("/hours", json=input_data, headers={"Content-Type": "abc"})
            decoded_response = response.data.decode()
            self.assertEqual(BAD_REQUEST, response.status_code)
            if self._app.config["DEBUG"]:
                self.assertTrue(all(x in decoded_response for x in
                    ["Did not attempt to load JSON data because the request Content-Type was not",
                    "application/json"]))
            else:
                self.assertIn(
                    "The browser (or proxy) sent a request that this server could not understand.",
                    decoded_response)

        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_hours_get(self):
        """GET request: hours endpoint."""
        try:
            response = self._client.get("/hours")
            decoded_response = response.data.decode()
            self.assertEqual(METHOD_NOT_ALLOWED, response.status_code)
            self.assertIn("Method Not Allowed", decoded_response)
        except JSONDecodeError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    @classmethod
    def tearDownClass(cls):
        """Class cleanup."""
        del cls._app
        del cls._client
