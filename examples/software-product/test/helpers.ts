import { createApp } from "../src/app.ts";
import { openDatabase } from "../src/database.ts";

/** A fresh app with an empty in-memory database, on a day the test chooses. */
export function setUp({ today = "2026-03-10" } = {}) {
  const db = openDatabase(":memory:");
  const app = createApp({ db, today: () => today });

  async function post(path: string, body: unknown) {
    const res = await app.request(path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: typeof body === "string" ? body : JSON.stringify(body),
    });
    return { status: res.status, body: await res.json() };
  }

  return { app, db, post };
}
