"""Utilities module."""

from typing import Union
import time
from marshmallow import Schema, fields, ValidationError, validates_schema
from marshmallow.validate import Range, OneOf


BAD_REQUEST = 400
OK = 200
METHOD_NOT_ALLOWED = 405
EVENT_OPEN = "open"
EVENT_CLOSE = "close"
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


class EventSchema(Schema):
    """Validation schema for restaurant event."""
    type = fields.String(
        allow_none=False, required=True, validate=OneOf([EVENT_OPEN, EVENT_CLOSE]))
    value = fields.Integer(
        allow_none=False, required=True, validate=Range(
            min=0, max=86399, min_inclusive=True,
            error="Must fall within the range [0...86399]."))


class ScheduleSchema(Schema):
    """Validation schema for restaurant schedule."""
    monday = fields.List(fields.Nested(EventSchema))
    tuesday = fields.List(fields.Nested(EventSchema))
    wednesday = fields.List(fields.Nested(EventSchema))
    thursday = fields.List(fields.Nested(EventSchema))
    friday = fields.List(fields.Nested(EventSchema))
    saturday = fields.List(fields.Nested(EventSchema))
    sunday = fields.List(fields.Nested(EventSchema))


    @validates_schema
    def validate_data(self, data: dict, **kwargs) -> None:
        """Custom extra validation against adjacent identical event types."""
        # first, 'sort' the data. Can't do proper validation without the data sorted by weekdays;
        # also, sort the events in a day based on their timestamp.
        # This helps in detecting overlapping intervals; if 2 intervals overlap, we'll be having
        # 2 adjacent identical events and it's gonna raise a ValidationError.
        sorted_data = {}
        for day in WEEKDAYS:
            day_events = data.get(day.lower(), [])
            sorted_data[day] = sorted(day_events, key=lambda x: x["value"])

        # next, create a timeline of events:
        # map an event as a 2-digit integer (no leading zeroes):
        # first digit: the day digit (0-6)
        # second digit: 1 = close events, 0 = open events
        # this way we can detect unreasonable (+24hrs) gaps between open and close events
        events = []
        for day, event_list in sorted_data.items():
            for event in event_list:
                new_event = (WEEKDAYS.index(day) * 10) + (0 if event["type"] == EVENT_OPEN else 1)
                events.append(new_event)

        # detect unreasonable gaps between closing and opening events;
        # in other words, closing should occur the next day at the latest.
        for event in events:
            if event & 1:   # event is closing type
                if event - 1 not in events and (event - 11) % 70 not in events:
                    raise ValidationError("Closed event not matched by a recent open event")
            else:           # event is opening type
                if event + 1 not in events and (event + 11) % 70 not in events:
                    raise ValidationError("Open event not matched by a recent closed event")

        # events edging the schedule must not be of same type
        if events and events[0] & 1 is events[-1] & 1:
            raise ValidationError("Schedule cannot start and end with the same event type")

        # can't have adjacent identical events
        consec = any(1 for i in range(len(events) - 1) if events[i] & 1 is events[i + 1] & 1)
        if consec:
            raise ValidationError("Cannot have 2 consecutive identical events in a schedule")


def timestamp_format(seconds: Union[int, float]) -> str:
    """Convert seconds since 00:00:00 to human-readable HH:MM AM/PM format."""
    if not isinstance(seconds, (int, float)):
        raise TypeError("Timestamp must be an integer or a floating point number.")
    if seconds < 0 or seconds > 86399:
        raise ValueError("Timestamp must be expressed as seconds between 0 and 86399.")
    result = time.strftime(
        f"%-I{':%M' if int(seconds) % 3600 > 0 else ''} %p",
        time.gmtime(seconds))
    return result


def translate(schedule: dict) -> str:
    """Translate seconds [0...86399] to human-readable AM-PM format."""
    # ensure the data is 'sorted' by weekdays.
    events = {i: schedule.get(i.lower(), []) for i in WEEKDAYS}
    output: dict = {i: [] for i in WEEKDAYS}
    open_time = None
    open_day = None
    last_week_close_time = None
    last_busy_day = None

    for day, event_list in events.items():
        for event in event_list:
            if event["type"] == EVENT_OPEN:
                open_time = timestamp_format(event["value"])
                open_day = day
                last_busy_day = day
            elif event["type"] == EVENT_CLOSE:
                close_time = timestamp_format(event["value"])
                if open_time:
                    output[open_day].append(f"{open_time} - {close_time}")
                else:
                    last_week_close_time = close_time
    if last_week_close_time:
        output[last_busy_day].append(f"{open_time} - {last_week_close_time}")

    result = "\n".join([f"{day}: {', '.join(output[day]) or 'Closed'}" for day in output])
    return result
