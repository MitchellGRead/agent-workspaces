import { Hono, type Context } from "hono";
import type { Db } from "./database.ts";
import { checkInDateError } from "./dates.ts";
import { calculateStreaks } from "./streaks.ts";

const BAD_BODY = { error: "body must be a JSON object" };
const NO_HABIT = { error: "no such habit" };

type Options = {
  db: Db;
  /** Returns today's date as YYYY-MM-DD. Passed in so tests can fix the date. */
  today: () => string;
};

export function createApp({ db, today }: Options) {
  const app = new Hono();

  const insertHabit = db.prepare("INSERT INTO habits (name) VALUES (?)");
  const findHabit = db.prepare("SELECT id FROM habits WHERE id = ?");
  const insertCheckIn = db.prepare(
    "INSERT INTO check_ins (habit_id, date) VALUES (?, ?) ON CONFLICT DO NOTHING",
  );
  const listCheckIns = db
    .prepare<[number], string>("SELECT date FROM check_ins WHERE habit_id = ? ORDER BY date")
    .pluck();

  app.get("/health", (c) => c.json({ status: "ok" }));

  app.post("/habits", async (c) => {
    const body = await readBody(c);
    if (!body) return c.json(BAD_BODY, 400);

    const name = typeof body.name === "string" ? body.name.trim() : "";
    if (!name) return c.json({ error: "name is required" }, 400);

    const { lastInsertRowid } = insertHabit.run(name);
    return c.json({ id: Number(lastInsertRowid), name }, 201);
  });

  app.post("/habits/:id/check-ins", async (c) => {
    const habitId = parseId(c.req.param("id"));
    if (habitId === null || !findHabit.get(habitId)) return c.json(NO_HABIT, 404);

    const body = await readBody(c);
    if (!body) return c.json(BAD_BODY, 400);

    const { date } = body;
    const error = checkInDateError(date, today());
    if (error) return c.json({ error }, 400);

    const { changes } = insertCheckIn.run(habitId, date);
    return c.json({ habitId, date }, changes === 1 ? 201 : 200);
  });

  app.get("/habits/:id/streak", (c) => {
    const habitId = parseId(c.req.param("id"));
    if (habitId === null || !findHabit.get(habitId)) return c.json(NO_HABIT, 404);

    return c.json({ habitId, ...calculateStreaks(listCheckIns.all(habitId), today()) });
  });

  return app;
}

/** The request's JSON body, or null if it isn't a JSON object. */
async function readBody(c: Context): Promise<Record<string, unknown> | null> {
  const body: unknown = await c.req.json().catch(() => null);
  return typeof body === "object" && !Array.isArray(body) ? (body as Record<string, unknown>) : null;
}

function parseId(text: string): number | null {
  return /^[1-9]\d*$/.test(text) ? Number(text) : null;
}
