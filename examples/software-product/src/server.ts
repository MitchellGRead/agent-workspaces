import { serve } from "@hono/node-server";
import { createApp } from "./app.ts";
import { openDatabase } from "./database.ts";
import { utcToday } from "./dates.ts";

const port = Number(process.env.PORT ?? 3000);
const app = createApp({ db: openDatabase("habits.db"), today: utcToday });

serve({ fetch: app.fetch, hostname: "127.0.0.1", port }, (info) => {
  console.log(`Habit streaks API: http://localhost:${info.port}`);
});
