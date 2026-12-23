import { expect, test } from "vitest";
import { utcToday } from "../src/dates.ts";

test("today is the date in UTC, whatever the local time zone", () => {
  expect(utcToday(new Date("2026-03-10T23:30:00-08:00"))).toBe("2026-03-11");
});
