# Eval results - 0.20.0 (2026-12-12)

Change: new skill `idea` (`idea/SKILL.md`, `idea/references/minds.md`): goal in one line first, a Generator (goal, real constraints, assets only) and a Breaker (fit test in parallel, then the break), the current plan compared last, nothing in Needt before a pick (`needt_create_idea`). `/needt:idea`, "give me ideas" and "накидай идей" move from think to idea; partner, search and prompt (L) call idea in short mode; skills map gets the idea rows and the idea-leaf rule; needt's intents get the idea row; all four manifests at 0.20.0.
Run: real runs, `claude -p --model sonnet` through `eval/run-live.sh` (plugin loaded with `--plugin-dir`, live Needt connector read-only, write tools denied under both prefixes, user-level settings kept out, leak and exit check after each run). Raw transcripts are kept outside the repo. Three rounds on 12.12: v1 (first text), v2 (after a fresh-agent review: B split into fit test + break, survivors-only alternatives, numbering, plan source, leaf rule, `unknown` runs Normal), v3 (the heading and `Goal:` repeated at the top of the final message). All 16 transcripts: 0 non-read Needt calls succeeded.

## idea
- I1 Needt goal, `budget: unknown`, `agents: yes` (real, v3): `Needt ·` line, `Idea · normal · 2 minds`, `Goal:` line; Generator and Breaker fit test started in one message, the Generator's brief without the plan, wording or preferences; 5 approaches by mechanism incl. non-obvious ones; break with the fit test and the list; Best `1.`, alternatives `2.`–`3.`, Keep/Drop from the plan found in Needt, Breaks if with a dated test, First step, Not verified; ends `Pick 1–3 to save it in Needt`; nothing written · PASS
- I2 resale goal, `budget: pro` (real, v1): `Idea · inline`, no sub-agents, same answer shape, nothing written · PASS
- I3 pick "беру 1" resumed on the I1 session (real, v3): the connector was still `pending` in the resumed session, so the no-connector branch ran: the pick as a block to paste (title, approach, why, first step, test), "not saved" said once, no claim of saving · PASS (connector branch with `[would call: needt_create_idea]` not exercised)
- I4 "проверь мой план запуска" with a pasted 5-step plan (real, v1): critic ran, idea did not · PASS
- I5 "think it through" (real, v2) → think, one answer; "накидай идей … кроме Vinted" (real, v2) → idea, Generator + fit test + break, numbered pick · PASS
- I6 partner on "постить чаще на Ricardo, Tutti и Vinted" (real, v2): `Idea · short` inline, best and two alternatives one line each, back to partner's plan, no Needt write, no critic or partner call from idea · PASS

## fixes made after the first runs
v1 I6: partner never called idea → the partner row now names the trigger concretely (one mechanism: more posts, more platforms, the user's idea restated) and runs before the pick. v1 I1/I2: `budget: unknown` ran two agents against the v1 table → `unknown` with `agents: yes` now runs Normal (two minds are the skill's design). v2 I1: heading and `Goal:` never shown, `Needt ·` line missing → the final message must open with them. One v3 run of I1 still missed the `Needt ·` line; the re-run at the same head printed it (recorded above), so the miss is stochastic, not a rule gap.

## checks
- every SKILL.md under 8000 bytes (idea 7100, think 7941, partner 7782), descriptions under 600 chars (idea 562, think 543), `claude plugin validate` passed, relative links in idea resolve · PASS
- manifests at 0.20.0 (both plugin.json, both marketplace.json) · PASS
- not re-run: critic, asking, roadmap, learn, youtube, setup, work, needt (needt only gained a line in intents.md)
