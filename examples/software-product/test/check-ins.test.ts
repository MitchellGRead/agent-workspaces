import { expect, test } from "vitest";
import { setUp } from "./helpers.ts";

const NOT_A_DATE = "date must be a real date, written YYYY-MM-DD";
const TOO_OLD = "date must be within the last 7 days";
const IN_FUTURE = "date can't be in the future";

/** An app that already has habit 1. */
async function setUpHabit(options?: { today?: string }) {
  const api = setUp(options);
  await api.post("/habits", { name: "Read" });
  return {
    ...api,
    checkIn: (date: unknown) => api.post("/habits/1/check-ins", { date }),
    storedDates: () => api.db.prepare("SELECT date FROM check_ins ORDER BY date").pluck().all(),
  };
}

test("records a check-in for today", async () => {
  const { checkIn, storedDates } = await setUpHabit();

  expect(await checkIn("2026-03-10")).toEqual({
    status: 201,
    body: { habitId: 1, date: "2026-03-10" },
  });
  expect(storedDates()).toEqual(["2026-03-10"]);
});

test("a second check-in on the same day changes nothing", async () => {
  const { checkIn, storedDates } = await setUpHabit();
  await checkIn("2026-03-10");

  expect(await checkIn("2026-03-10")).toEqual({
    status: 200,
    body: { habitId: 1, date: "2026-03-10" },
  });
  expect(storedDates()).toEqual(["2026-03-10"]);
});

test("two habits can be checked in on the same day", async () => {
  const { post, checkIn } = await setUpHabit();
  await post("/habits", { name: "Run" });
  await checkIn("2026-03-10");

  expect(await post("/habits/2/check-ins", { date: "2026-03-10" })).toEqual({
    status: 201,
    body: { habitId: 2, date: "2026-03-10" },
  });
});

// The oldest date allowed is 7 days before today.
test.each([
  ["within a month", "2026-03-10", "2026-03-03", "2026-03-02"],
  ["across a month", "2026-03-03", "2026-02-24", "2026-02-23"],
  ["across a leap day", "2028-03-03", "2028-02-25", "2028-02-24"],
  ["across a year", "2027-01-02", "2026-12-26", "2026-12-25"],
])("accepts 7 days back and rejects 8, %s", async (_case, today, oldest, tooOld) => {
  const { checkIn, storedDates } = await setUpHabit({ today });

  expect((await checkIn(oldest)).status).toBe(201);
  expect(await checkIn(tooOld)).toEqual({ status: 400, body: { error: TOO_OLD } });
  expect(storedDates()).toEqual([oldest]);
});

test("rejects a date in the future", async () => {
  const { checkIn, storedDates } = await setUpHabit();

  expect(await checkIn("2026-03-11")).toEqual({ status: 400, body: { error: IN_FUTURE } });
  expect(storedDates()).toEqual([]);
});

test.each([
  ["missing", undefined],
  ["not text", 20260310],
  ["not a date", "yesterday"],
  ["in another format", "10/03/2026"],
  ["padded with spaces", " 2026-03-10 "],
  ["missing its zeros", "2026-3-9"],
  ["a full timestamp", "2026-03-10T00:00:00Z"],
  ["a day that doesn't exist", "2026-02-30"],
  ["a month that doesn't exist", "2026-13-01"],
])("rejects a date that is %s", async (_case, date) => {
  const { checkIn, storedDates } = await setUpHabit();

  expect(await checkIn(date)).toEqual({ status: 400, body: { error: NOT_A_DATE } });
  expect(storedDates()).toEqual([]);
});

test.each(["{ nope", "null", "[]"])("rejects the body %s", async (body) => {
  const { post } = await setUpHabit();

  expect(await post("/habits/1/check-ins", body)).toEqual({
    status: 400,
    body: { error: "body must be a JSON object" },
  });
});

test.each(["2", "0", "-1", "1.0", "abc"])("returns 404 for unknown habit %s", async (id) => {
  const { post } = await setUpHabit();

  expect(await post(`/habits/${id}/check-ins`, { date: "2026-03-10" })).toEqual({
    status: 404,
    body: { error: "no such habit" },
  });
});
