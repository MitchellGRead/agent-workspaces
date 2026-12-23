import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { expect, test } from "vitest";
import { openDatabase } from "../src/database.ts";

test("data is still there after the database is reopened", () => {
  const folder = mkdtempSync(join(tmpdir(), "habit-streaks-"));
  try {
    const path = join(folder, "habits.db");
    const first = openDatabase(path);
    first.prepare("INSERT INTO habits (name) VALUES ('Read')").run();
    first.close();

    const second = openDatabase(path);
    expect(second.prepare("SELECT name FROM habits").pluck().all()).toEqual(["Read"]);
    second.close();
  } finally {
    rmSync(folder, { recursive: true });
  }
});
