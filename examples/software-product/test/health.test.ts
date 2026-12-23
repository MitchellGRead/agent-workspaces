import { expect, test } from "vitest";
import { setUp } from "./helpers.ts";

test("GET /health says the API is up", async () => {
  const { app } = setUp();
  const res = await app.request("/health");

  expect(res.status).toBe(200);
  expect(await res.json()).toEqual({ status: "ok" });
});
