import Database from "better-sqlite3";

export type Db = Database.Database;

/** Opens the database and creates the tables if they aren't there yet. */
export function openDatabase(path: string): Db {
  const db = new Database(path);

  db.exec(`
    CREATE TABLE IF NOT EXISTS habits (
      id   INTEGER PRIMARY KEY,
      name TEXT NOT NULL
    ) STRICT;

    CREATE TABLE IF NOT EXISTS check_ins (
      habit_id INTEGER NOT NULL REFERENCES habits (id),
      date     TEXT    NOT NULL,
      PRIMARY KEY (habit_id, date)
    ) STRICT;
  `);

  return db;
}
