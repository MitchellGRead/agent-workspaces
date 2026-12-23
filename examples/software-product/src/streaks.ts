import { daysBetween } from "./dates.ts";

export type Streaks = { current: number; longest: number };

/**
 * Works out a habit's streaks from every date it was checked in.
 * Dates must be oldest first, with no duplicates. Rules: decision 0001.
 */
export function calculateStreaks(dates: string[], today: string): Streaks {
  let run = 0;
  let longest = 0;
  let previous: string | undefined;

  for (const date of dates) {
    const continues = previous !== undefined && daysBetween(previous, date) === 1;
    run = continues ? run + 1 : 1;
    longest = Math.max(longest, run);
    previous = date;
  }

  // The last run is still alive if it reached today or yesterday.
  const alive = previous !== undefined && daysBetween(previous, today) <= 1;
  return { current: alive ? run : 0, longest };
}
