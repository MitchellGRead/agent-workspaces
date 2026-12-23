import { describe, expect, test } from "vitest";
import { calculateStreaks } from "../src/streaks.ts";
import { setUp } from "./helpers.ts";

describe("calculateStreaks", () => {
  const today = "2026-03-10";

  test.each([
    ["no check-ins", [], { current: 0, longest: 0 }],
    ["only today", ["2026-03-10"], { current: 1, longest: 1 }],
    ["only yesterday: today isn't over yet", ["2026-03-09"], { current: 1, longest: 1 }],
    ["only two days ago: the streak is broken", ["2026-03-08"], { current: 0, longest: 1 }],
    ["a run up to today", ["2026-03-08", "2026-03-09", "2026-03-10"], { current: 3, longest: 3 }],
    ["a run up to yesterday", ["2026-03-08", "2026-03-09"], { current: 2, longest: 2 }],
    [
      "a gap, with the longer run first",
      ["2026-03-04", "2026-03-05", "2026-03-06", "2026-03-09", "2026-03-10"],
      { current: 2, longest: 3 },
    ],
    [
      "a gap, with the longer run last",
      ["2026-03-05", "2026-03-08", "2026-03-09", "2026-03-10"],
      { current: 3, longest: 3 },
    ],
    [
      "a broken streak keeps its longest",
      ["2026-02-01", "2026-02-02", "2026-02-03"],
      { current: 0, longest: 3 },
    ],
  ])("%s", (_case, dates, expected) => {
    expect(calculateStreaks(dates, today)).toEqual(expected);
  });

  test.each([
    ["a month", ["2026-02-27", "2026-02-28", "2026-03-01"]],
    ["a leap day", ["2028-02-28", "2028-02-29", "2028-03-01"]],
    ["a year", ["2026-12-30", "2026-12-31", "2027-01-01"]],
  ])("counts across the end of %s", (_case, dates) => {
    expect(calculateStreaks(dates, dates[2]!)).toEqual({ current: 3, longest: 3 });
  });

  test("29 February is a gap when it's missed", () => {
    expect(calculateStreaks(["2028-02-28", "2028-03-01"], "2028-03-01")).toEqual({
      current: 1,
      longest: 1,
    });
  });
});

describe("GET /habits/:id/streak", () => {
  async function getStreak(app: ReturnType<typeof setUp>["app"], id: string) {
    const res = await app.request(`/habits/${id}/streak`);
    return { status: res.status, body: await res.json() };
  }

  test("a new habit has no streak", async () => {
    const { app, post } = setUp();
    await post("/habits", { name: "Read" });

    expect(await getStreak(app, "1")).toEqual({
      status: 200,
      body: { habitId: 1, current: 0, longest: 0 },
    });
  });

  // The worked example in decision 0001, with check-ins sent out of order.
  test("filling a gap joins two streaks", async () => {
    const { app, post } = setUp({ today: "2026-03-10" });
    await post("/habits", { name: "Read" });
    for (const date of ["2026-03-10", "2026-03-06", "2026-03-09", "2026-03-07"]) {
      await post("/habits/1/check-ins", { date });
    }
    expect((await getStreak(app, "1")).body).toEqual({ habitId: 1, current: 2, longest: 2 });

    await post("/habits/1/check-ins", { date: "2026-03-08" });
    expect((await getStreak(app, "1")).body).toEqual({ habitId: 1, current: 5, longest: 5 });
  });

  test("a duplicate check-in doesn't change the streak", async () => {
    const { app, post } = setUp({ today: "2026-03-10" });
    await post("/habits", { name: "Read" });
    for (const date of ["2026-03-09", "2026-03-10", "2026-03-10"]) {
      await post("/habits/1/check-ins", { date });
    }

    expect((await getStreak(app, "1")).body).toEqual({ habitId: 1, current: 2, longest: 2 });
  });

  test("each habit has its own streak", async () => {
    const { app, post } = setUp({ today: "2026-03-10" });
    await post("/habits", { name: "Read" });
    await post("/habits", { name: "Run" });
    await post("/habits/1/check-ins", { date: "2026-03-09" });
    await post("/habits/2/check-ins", { date: "2026-03-10" });

    expect((await getStreak(app, "1")).body).toEqual({ habitId: 1, current: 1, longest: 1 });
    expect((await getStreak(app, "2")).body).toEqual({ habitId: 2, current: 1, longest: 1 });
  });

  test.each(["2", "0", "1.0", "abc"])("returns 404 for unknown habit %s", async (id) => {
    const { app, post } = setUp();
    await post("/habits", { name: "Read" });

    expect(await getStreak(app, id)).toEqual({ status: 404, body: { error: "no such habit" } });
  });
});
