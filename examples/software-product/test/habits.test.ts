import { expect, test } from "vitest";
import { setUp } from "./helpers.ts";

test("creates a habit", async () => {
  const { post } = setUp();

  expect(await post("/habits", { name: "Read" })).toEqual({
    status: 201,
    body: { id: 1, name: "Read" },
  });
  expect(await post("/habits", { name: "Run" })).toEqual({
    status: 201,
    body: { id: 2, name: "Run" },
  });
});

test("trims spaces around the name", async () => {
  const { post } = setUp();

  expect((await post("/habits", { name: "  Read " })).body).toEqual({ id: 1, name: "Read" });
});

test.each([
  ["missing", {}],
  ["empty", { name: "" }],
  ["only spaces", { name: "   " }],
  ["not text", { name: 42 }],
])("rejects a name that is %s", async (_case, body) => {
  const { post, db } = setUp();

  expect(await post("/habits", body)).toEqual({
    status: 400,
    body: { error: "name is required" },
  });
  expect(db.prepare("SELECT * FROM habits").all()).toEqual([]);
});

test.each(["{ nope", "null", "[]"])("rejects the body %s", async (body) => {
  const { post } = setUp();

  expect(await post("/habits", body)).toEqual({
    status: 400,
    body: { error: "body must be a JSON object" },
  });
});
