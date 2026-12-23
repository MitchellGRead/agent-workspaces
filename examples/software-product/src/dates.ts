const DAY_IN_MS = 24 * 60 * 60 * 1000;
const BACKFILL_DAYS = 7;

/** Today's date in UTC, as YYYY-MM-DD. */
export function utcToday(now = new Date()): string {
  return now.toISOString().slice(0, 10);
}

/** What's wrong with a check-in date, or null if it's fine. Rules: decision 0001. */
export function checkInDateError(date: unknown, today: string): string | null {
  if (!isRealDate(date)) return "date must be a real date, written YYYY-MM-DD";

  const daysAgo = (Date.parse(today) - Date.parse(date)) / DAY_IN_MS;
  if (daysAgo < 0) return "date can't be in the future";
  if (daysAgo > BACKFILL_DAYS) return `date must be within the last ${BACKFILL_DAYS} days`;
  return null;
}

function isRealDate(text: unknown): text is string {
  if (typeof text !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(text)) return false;

  // JavaScript can roll 30 February over to 2 March, so check the date comes back unchanged.
  const time = Date.parse(`${text}T00:00:00Z`);
  return !Number.isNaN(time) && utcToday(new Date(time)) === text;
}
