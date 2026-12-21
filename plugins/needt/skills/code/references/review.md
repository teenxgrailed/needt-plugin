# Review — a diff, a PR, your own work (mode of code)

A review answers two separate questions, and one must not hide the other:

- **Right thing?** Does the diff do what was asked: missing parts, extra parts, a requirement
  misread.
- **Right way?** Does it break, leak, lose data, slow down, or go against the repo's rules.

## How

1. Fix the range: the PR, or the branch against its merge base. Read the request it serves (the
   issue, the task, the message). No request to be found → say so and review the second question.
2. **S or M**: two passes here, one per question. **L**: two fresh reviewers in parallel, one per
   question, when the budget allows sub-agents; when it does not, two separate passes here, and
   the report says nobody else looked ([delegation](../../needt/references/delegation.md)).
   Give each the diff and the request, and "find what is wrong". Never your own conclusion, the
   other reviewer's notes, or "I already checked X": an answer handed over comes back confirmed.
3. Check each finding against the code before showing it. A finding names the file and line, the
   input or state that triggers it, and what goes wrong. No trigger → drop it.
4. Sort: **breaks** (fix before merge) · **risk** (say when it bites) · **nit** (one line for all).
   Report the two questions apart. Nothing found is a result: say what was looked at.

## Look here first

- The unhappy path: empty, null, twice, late, offline, a second user, a very large input.
- Who may call it: every new route or action checks the user **and** that the row is theirs.
- Money and time: units, rounding, time zones, a retry that charges twice.
- Migrations: old code against the new schema while both run; a way back; locks on a big table.
- The bar: skipped tests, silenced warnings, widened types, swallowed errors.
- Tests that cannot fail: the expected value computed by the code under test, a mock testing a mock.

## Receiving a review

Check a comment against the code before acting on it. Right → fix it and say what changed.
Wrong → say why, with the line that shows it. Unclear → ask before touching the related ones.
No thanks, no agreement in advance. Stop after two rounds that change nothing real.
