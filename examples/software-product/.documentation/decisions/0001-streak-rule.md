# 0001: What counts as a streak

**Date:** 2026-12-22. **Status:** accepted.

## Decision

- A streak is a run of consecutive calendar days, each with a check-in.
- The client sends the check-in date as `YYYY-MM-DD`. "Today" is the current date in UTC.
- Past days can be submitted, up to 7 days before today. They count like any other day,
  so filling a gap can join two streaks into one.
- A date more than 7 days before today, or after today, is rejected with a 400.
- A second check-in for the same habit and day changes nothing.
- The current streak is the run that ends today or yesterday. A missing check-in today
  doesn't break it until the day is over. If neither day has a check-in, it is 0.

## Example

Today is 10 March. There are check-ins on 6, 7, 9 and 10 March.

- The current streak is 2 (9 and 10 March).
- Submitting 8 March fills the gap, and the current streak becomes 5.
- Submitting 3 March is accepted (7 days back). Submitting 2 March gets a 400.

## Why

- People forget to check in on the day, so a late entry shouldn't cost them the streak.
- The 7-day limit stops someone building a long streak after the fact.
- UTC keeps the example simple.

## What it costs

- Near midnight, a user's local date can differ from the server's, so a check-in for
  their "today" can be rejected as a future date.
- A streak can be built up to 7 days after the fact, so it isn't proof of a daily habit.

## What follows from it

Because past days can arrive late, work streaks out from the full set of check-in
dates. A counter that only goes up by one would be wrong after a backfill.
