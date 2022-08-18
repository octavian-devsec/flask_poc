"""Test data JSON-formatted strings."""

EMPTY_SCHEDULE_PAYLOAD = """
{
    "monday": [
    ],
    "tuesday": [
    ],
    "wednesday": [
    ],
    "thursday": [
    ],
    "friday": [
    ],
    "saturday": [
    ],
    "sunday": [
    ]
}
"""

EMPTY_SCHEDULE_EXPECTED_OUTPUT = """Monday: Closed
Tuesday: Closed
Wednesday: Closed
Thursday: Closed
Friday: Closed
Saturday: Closed
Sunday: Closed"""

OPEN_SUNDAY_CLOSE_MONDAY_PAYLOAD = """
{
    "monday": [
        {"type": "close", "value": 10800}
    ],
    "tuesday": [
    ],
    "wednesday": [
    ],
    "thursday": [
    ],
    "friday": [
    ],
    "saturday": [
    ],
    "sunday": [
        {"type": "open", "value": 64800}
    ]
}
"""

OPEN_SUNDAY_CLOSE_MONDAY_EXPECTED_OUTPUT = """Monday: Closed
Tuesday: Closed
Wednesday: Closed
Thursday: Closed
Friday: Closed
Saturday: Closed
Sunday: 6 PM - 3 AM"""

GOOD_PAYLOAD_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_001 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 6 PM
Wednesday: 10 AM - 6 PM
Thursday: 10 AM - 6 PM
Friday: 10 AM - 6 PM
Saturday: 10 AM - 6 PM
Sunday: 10 AM - 6 PM"""

GOOD_PAYLOAD_002 = """
{
    "monday": [
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_002 = """Monday: Closed
Tuesday: 8:20 AM - 6 PM
Wednesday: 10 AM - 6 PM
Thursday: 10 AM - 6 PM
Friday: 10 AM - 6 PM
Saturday: 10 AM - 6 PM
Sunday: 10 AM - 6 PM"""

GOOD_PAYLOAD_003 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
    ]
}
"""

GOOD_EXPECTED_OUTPUT_003 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 6 PM
Wednesday: 10 AM - 6 PM
Thursday: 10 AM - 6 PM
Friday: 10 AM - 6 PM
Saturday: 10 AM - 6 PM
Sunday: Closed"""

GOOD_PAYLOAD_004 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_004 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 6 PM
Wednesday: Closed
Thursday: 10 AM - 6 PM
Friday: 10 AM - 6 PM
Saturday: 10 AM - 6 PM
Sunday: 10 AM - 6 PM"""

GOOD_PAYLOAD_005 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 64800}
    ],
    "saturday": [
        {"type": "close", "value": 7200},
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_005 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 6 PM
Wednesday: 10 AM - 6 PM
Thursday: 10 AM - 6 PM
Friday: 6 PM - 2 AM
Saturday: 10 AM - 6 PM
Sunday: 10 AM - 6 PM"""

GOOD_PAYLOAD_006 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 50400},
        {"type": "open", "value": 64800},
        {"type": "close", "value": 81000}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_006 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 6 PM
Wednesday: 10 AM - 6 PM
Thursday: 10 AM - 6 PM
Friday: 10 AM - 2 PM, 6 PM - 10:30 PM
Saturday: 10 AM - 6 PM
Sunday: 10 AM - 6 PM"""

BAD_PAYLOAD_MULTIPLE_IDENTICAL_DAYS_001 = """
{
    "monday": [
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "monday": [
        {"type": "open", "value": 36000}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
"""



BAD_PAYLOAD_INVALID_JSON_001 = "123abc"

BAD_PAYLOAD_GAP_001 = """
{
    "monday": [],
    "tuesday": [
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 3600},
        {"type": "close", "value": 3800},
        {"type": "open", "value": 43200}
    ]
}
"""

BAD_PAYLOAD_GAP_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000}
    ],
    "sunday": [
    ]
}
"""

BAD_PAYLOAD_EDGE_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000}
    ]
}
"""

BAD_PAYLOAD_EDGE_002 = """
{
    "monday": [
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_EDGE_003 = """
{
    "wednesday": [
        {"type": "close", "value": 64800}
    ]
}
"""

BAD_PAYLOAD_EDGE_004 = """
{
    "wednesday": [
        {"type": "open", "value": 64800}
    ]
}
"""

BAD_PAYLOAD_ADJACENT_IDENTICAL_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "open", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_ADJACENT_IDENTICAL_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "close", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_OVERLAPPING_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800},
        {"type": "open", "value": 37000},
        {"type": "close", "value": 63800}
    ],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_OVERLAPPING_002 = """
{
    "monday": [
        {"type": "open", "value": 36000}
    ],
    "tuesday": [
        {"type": "close", "value": 45000},
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "wednesday": [],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

PAYLOAD_MISSING_DAY_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

GOOD_EXPECTED_OUTPUT_MISSING_DAY_001 = """Monday: 10 AM - 6 PM
Tuesday: 8:20 AM - 10 AM
Wednesday: Closed
Thursday: 10 AM - 6 PM
Friday: 10 AM - 10:08 AM
Saturday: 10 AM - 10:08 AM
Sunday: 10 AM - 10:08 AM"""

BAD_PAYLOAD_WRONG_EVENT_KEY_001 = """
{
    "monday": [
        {"typo": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_WRONG_EVENT_KEY_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "values": 30000},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_EMPTY_EVENT_KEY_001 = """
{
    "monday": [
        {"": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_EMPTY_EVENT_KEY_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "": 30000},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_001 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": -1200},
        {"type": "close", "value": 36000}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_OUT_OF_BOUNDS_VALUE_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 86400}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_001 = """
{
    "monday": [
        {"type": "not-so-open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""

BAD_PAYLOAD_UNKNOWN_EVENT_TYPE_002 = """
{
    "monday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 36000}
    ],
    "wednesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "thursday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ],
    "friday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ],
    "saturday": [
        {"type": "open", "value": 36000},
        {"type": "almost-closed", "value": 36500}
    ],
    "sunday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 36500}
    ]
}
"""