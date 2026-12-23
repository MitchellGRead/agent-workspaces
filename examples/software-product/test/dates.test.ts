import { afterEach, expect, test, vi } from "vitest";
import { utcToday } from "../src/dates.ts";

afterEach(() => {
  vi.unstubAllEnvs();
});

test("today is the date in UTC, whatever the local time zone", () => {
  vi.stubEnv("TZ", "America/Vancouver");

  // Still 10 March in Vancouver, already 11 March in UTC.
  expect(utcToday(new Date("2026-03-11T02:00:00Z"))).toBe("2026-03-11");
});
