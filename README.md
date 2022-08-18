## Overview
This is a Flask application featuring one endpoint that accepts a JSON-formatted
schedule of a restaurant and that returns the schedule in a human-readable text format.

## Running the app / tests
Install needed dependencies
```bash
pip3 install -r requirements
```
Once inside the main directory:
- run the app:
```bash
python3 hours.py
```
- test the endpoint:
```bash
curl --header "Content-Type: application/json" --request POST --data '{"monday": [], "tuesday": [{"type": "open", "value": 36000}, {"type": "close", "value": 64800}], "wednesday": [], "thursday": [{"type":"open", "value": 37800}, {"type": "close", "value": 64800}], "friday": [{"type": "open", "value": 36000}], "saturday": [{"type": "close", "value": 3600}, {"type": "open", "value": 36000}], "sunday": [{"type": "close", "value": 3600}, {"type": "open", "value": 43200}, {"type": "close", "value": 75600}]}' http://127.0.0.1:5000/hours
```
The output should then be:
```bash
Monday: Closed
Tuesday: 10 AM - 6 PM
Wednesday: Closed
Thursday: 10:30 AM - 6 PM
Friday: 10 AM - 1 AM
Saturday: 10 AM - 1 AM
Sunday: 12 PM - 9 PM
```
- run unit tests:
```bash
python3 -m unittest ./tests/unit/test_*
```
- run functional tests:
```bash
python3 -m unittest ./tests/functional/test_*
```

## Thoughts on current implementation
Currently, we're having the schedule in the following format:
```json
{
    "monday": [{"type": "close", "value": 500}],
    "tuesday": [
        {"type": "open", "value": 36000},
        {"type": "close", "value": 64800}
    ]
}
```
This, imho, presents some downsides:
1. Validation's typically being done on the values, not the keys themselves, but we'd need to also include the day in our validation - what if the JSON contained "January" instead of "Wednesday"?; currently it is raising a validation error on this particular case, but it's not elegant to have to manually specify variables such as "monday", "tuesday", "wednesday"...it'd be more elegant to have something like 'day = fields.String(allow_none=False, required=True, validate=OneOf(["monday", "tuesday"]))'
2. Some keys don't have the best names, especially those that may shadow some Python builtin functions; this can
be seen when writing the Marshmallow validation schemas.

3. What I'd probably do is adopt a slightly different JSON format and make it an array of events:
```json
[
    {
		"day": "monday",
		"typ": "close",
		"value": 500
	},
	{
		"day": "tuesday",
		"typ": "open",
		"value": 36000
	},
	{
		"day": "tuesday",
		"typ": "close",
		"value": 64800
	}
]
```
Using this flat array of events, we can be sure that serializing/deserializing to/from JSON will preserve the order of the events, as they are entered.
This is because JSON is guaranteed to preserve the order of an array. It does not preserve the order of the keys, though. And this is exactly what we
currently have: a collection of keys representing the days, whose values are arrays of events;

4. Notice how I need to sort the data twice? Once for proper validation and a second time when I have to do the data transformation?
That's because, another source for the potentially unordered data is that, based on what I currently know, I can't 100% rely on the JSON provider to
give accurate data. This only makes the validation steps maybe a bit more complex than they should be.

5. Still on the reliability of the JSON data provider, I catered for a few special cases which might occur:
- the restaurant can't be opened, say, on Friday afternoon and be closed only on Sunday; in other words, a restaurant closes the next day at the latest;
- the schedule must not contain 2 identical adjacent events (sorted chronologically, ofcourse), like "open" followed by another "open";
- the schedule must not have overlapped open-close cycles. It will simply fall into the above case, where adjacent identical events occur;

6. Another issue is represented by this: what if we get a JSON containing MULTIPLE IDENTICAL keys? Consider this:
```json
{
	"monday": [
        {"type": "close", "value": 64800}
    ],
    "tuesday": [
        {"type": "open", "value": 30000},
        {"type": "close", "value": 64800}
    ],
    "monday": [
        {"type": "open", "value": 36000}
    ]
	...
}
```
This is currently handled in the following manner:
- first, identical JSON keys are strongly discouraged. Some online JSON linters actually report this as an error;
- upon loading the data for serializing via Marshmallow, one of those keys gets lost. The first one, that is; the behavior is very similar to how we'd update a Python dictionary: last ```my_dict[my_key] = my_new_value``` statement takes over and overwrites what had been under ```my_key```;
- depending on the other keys and their values - so this is strictly circumstantial and highly dependent on the rest of the JSON - we do get validation errors. These validation errors could be, like I said, of various types, like "can't have consecutive identical events", or "can't start and end a week schedule with the same event", or "open event not matched by a recent close event", or "close event not matched by a recent open event". It's all depending on the config of the full JSON payload and on the ORDER of the values of that specific identical key (in our case, "monday").
