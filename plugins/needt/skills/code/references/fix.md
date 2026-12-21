# Fix — a bug, a failing test, a slow page (mode of code)

The order matters more than the cleverness: **see it fail, then explain it, then change it.**

## 1. See it fail

Get one command (or one click path) that fails with the user's own symptom: the same error, the
same wrong value. A nearby error is a different bug.

- Prefer the cheapest loop that is honest: a test, a script against the function, a request to
  the endpoint, a browser run, a replay of the real payload against a local or staging copy.
- Make it fast and repeatable. Flaky → run it in a loop until the failure rate is high enough to
  tell a fix from luck, and note the rate.
- Cut the case down until removing anything else makes the failure go away.
- **Obvious from the error and one line long** → fix it, then run the check. No loop needed.
- **Cannot reproduce** → say what was tried, and add the one log or ask for the one fact that
  would show it. Do not ship a guess as a fix.

## 2. Explain it

- Read the whole error and the first frame in our code. Check what changed: `git log` on the
  file, the last deploy, the last dependency update.
- Write 2–4 causes, each with a prediction that can fail: "if it is the cache, a request with the
  cache off is correct". Test the cheapest one that would rule out the most.
- Change one thing at a time. Temporary logs carry one unique tag, e.g. `[dbg-7f3a]`.
- In a chain (client → API → job → database) log what enters and leaves each step once, and find
  the first step where the value is already wrong. The fix goes there, not where it crashed.

## 3. Change it

1. Turn the reproduction into a test when the repo has a place for one.
2. Make the smallest change that removes the cause.
3. The check passes; then if you have not seen this exact check fail on the old code,
   undo your fix, watch it fail, put the fix back. By your own edit, never by stashing someone
   else's work.
4. Search for the same mistake elsewhere. Same cause, same risk → fix or name it.
5. Remove every tagged log (`grep` for the tag returns nothing).

## Slow, not broken

Measure first and write the number down. Find where the time goes with a profile or a query
plan. Change one thing, measure again, report before and after from the same machine and data.

## After three failed fixes

Stop. The picture of the system is wrong. Say what each attempt ruled out, question the design,
and bring the user one recommendation.
