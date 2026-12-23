# Changing the API

**Use it when:** adding or changing any behaviour of the API.

## Steps

1. The agent plans: the behaviour wanted, with an example request and response. It
   reads [`decisions/`](../decisions/) and asks about anything on the "Stop and ask" list
   in [`AGENTS.md`](../../AGENTS.md). Work bigger than one PR gets a plan in
   [`plans/`](../plans/) first; each PR is then one step of it.
2. The agent branches off `main`.
3. The agent writes the test first, runs it, and sees it fail for the right reason.
4. The agent writes the smallest code that passes.
5. The agent runs `pnpm check` and fixes what it finds.
6. The agent updates the docs if behaviour changed, including any system doc the change
   makes wrong. A new decision goes in
   [`decisions/`](../decisions/). If the PR is a step in a plan, it updates the plan too, and
   the last one closes it.
7. The agent opens a PR with what changed, why, and the `pnpm check` output. CI runs
   the same command.
8. An agent with fresh context reviews the PR, and breaks a throwaway copy of the code
   to see whether the tests notice. It gets the PR and this workspace, not
   the author's conversation.
9. The author agent fixes or answers each finding, then runs `pnpm check` again.
10. The owner reviews and merges.

## Done when

- `pnpm check` passes locally and in CI.
- Every finding from the fresh-context review is fixed or answered.
- The owner has merged the PR.
