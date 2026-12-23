import { Hono, type Context } from "hono";
import type { Db } from "./database.ts";
import { checkInDateError } from "./dates.ts";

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

  app.get("/health", (c) => c.json({ status: "ok" }));

  app.post("/habits", async (c) => {
    const name = await readText(c, "name");
    if (!name) return c.json({ error: "name is required" }, 400);

    const { lastInsertRowid } = insertHabit.run(name);
    return c.json({ id: Number(lastInsertRowid), name }, 201);
  });

  app.post("/habits/:id/check-ins", async (c) => {
    const habitId = parseId(c.req.param("id"));
    if (habitId === null || !findHabit.get(habitId)) {
      return c.json({ error: "no such habit" }, 404);
    }

    const date = await readText(c, "date");
    const error = checkInDateError(date, today());
    if (error) return c.json({ error }, 400);

    const { changes } = insertCheckIn.run(habitId, date);
    return c.json({ habitId, date }, changes === 1 ? 201 : 200);
  });

  return app;
}

/** A text field from the JSON body, trimmed. Empty if the body or the field is unusable. */
async function readText(c: Context, field: string): Promise<string> {
  const body: unknown = await c.req.json().catch(() => null);
  const value = (body as Record<string, unknown> | null)?.[field];
  return typeof value === "string" ? value.trim() : "";
}

function parseId(text: string): number | null {
  return /^[1-9]\d*$/.test(text) ? Number(text) : null;
}
