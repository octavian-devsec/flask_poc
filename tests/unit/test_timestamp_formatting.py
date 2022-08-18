"""Unit Tests for timestamp conversion."""

import unittest
from utilities import timestamp_format


class TimestampFormatTests(unittest.TestCase):
    """Testing the timestamp formatting functionality."""

    def test_timestamp_formatting_positive_flow_001(self):
        """Valid timestamp, fixed AM hours."""
        try:
            timestamp = 7200
            result = timestamp_format(timestamp)
            expected_result = "2 AM"
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_timestamp_formatting_positive_flow_002(self):
        """Valid timestamp, fixed PM hours."""
        try:
            timestamp = 54000
            result = timestamp_format(timestamp)
            expected_result = "3 PM"
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_timestamp_formatting_positive_flow_003(self):
        """Valid timestamp, AM hours and minutes."""
        try:
            timestamp = 9000
            result = timestamp_format(timestamp)
            expected_result = "2:30 AM"
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_timestamp_formatting_positive_flow_004(self):
        """Valid timestamp, PM hours and minutes."""
        try:
            timestamp = 79000
            result = timestamp_format(timestamp)
            expected_result = "9:56 PM"
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_timestamp_formatting_positive_flow_005(self):
        """Valid timestamp, floating point number."""
        try:
            timestamp = 7200.67
            result = timestamp_format(timestamp)
            expected_result = "2 AM"
            self.assertEqual(expected_result, result)
        except ValueError as exc:
            self.fail(f"Unexpected {type(exc).__name__} raised")

    def test_timestamp_formatting_out_of_bounds_timestamp_001(self):
        """Invalid timestamp, < 0."""
        with self.assertRaises(ValueError) as exc:
            timestamp = -79000
            _ = timestamp_format(timestamp)
        self.assertEqual(
            "Timestamp must be expressed as seconds between 0 and 86399.",
            str(exc.exception))

    def test_timestamp_formatting_out_of_bounds_timestamp_002(self):
        """Invalid timestamp, > 86399."""
        with self.assertRaises(ValueError) as exc:
            timestamp = 90000
            _ = timestamp_format(timestamp)
        self.assertEqual(
            "Timestamp must be expressed as seconds between 0 and 86399.",
            str(exc.exception))

    def test_timestamp_formatting_invalid_timestamp_001(self):
        """Invalid timestamp, alpha characters."""
        with self.assertRaises(TypeError) as exc:
            timestamp = "abc"
            _ = timestamp_format(timestamp)
        self.assertEqual(
            "Timestamp must be an integer or a floating point number.",
            str(exc.exception))
