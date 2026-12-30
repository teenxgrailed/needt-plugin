# Eval results - 0.23.0 (2026-12-30)

Change: `idea` is a skill of its own again (`/needt:idea`), with a wide mode (`idea/references/wide.md`); partner calls it inside step 3; asking may call it short.
Run: `claude -p --model sonnet` through `eval/run-live.sh` (this plugin only, live Needt connector read-only, write tools denied, guard after each run: 0 non-read Needt calls succeeded in all 5 runs). Triggers: the plugin alone, no connectors, one run per phrase. Raw transcripts are kept outside the repo.

## triggers
- "накидай идей, как ещё можно продавать…", "придумай что-то новое, на чём мне зарабатывать", "how else could I get my first users?", "у меня идей ноль, что делать с проектом" → idea · PASS
- "стоит ли брать Airwrap за 250…" and "подумай, как мне лучше построить неделю" → partner · PASS
- a pasted five-step launch plan → critic; "спасибо" → nothing · PASS

## idea
- I1 (first 20 payers for a planner, Max): `Idea · normal · 2 minds`, Generator brief without the plan or wording, fit test in parallel, a fresh Breaker, pick with a dated test and a stop number, nothing written · PASS
- I6 (partner, "post more often"): first run answered without calling idea; the rule moved from the table into partner's step 3 and the rerun read idea and printed `Idea · short` with the best and two alternatives · PASS on the second text
- I7 + I8 (new income, one own idea): first run returned the job search the person already had as the pick; the baseline rule was added. Rerun: rules agent and four lens generators first, no lens brief held the user's idea, a fresh Breaker, the own idea rejected with a licence rule and link, two routes, a demand test with a stop number, a stale vacancy dropped by the spot check · PASS on the second text

## Known misses
- The `Needt ·` line and the heading before the first agent were missing in the wide and normal runs; the heading and `Goal:` were in the final message. Same stochastic miss as in 0.20.0.

## Not run for this version
- I2 (inline on Pro), I3 (landing a pick), I9 (asking calls idea), trigger phrases in UK / DE / ES / FR, and all scenarios of the other skills.
- SkillSpector is not installed on this machine, so `release.sh` did not run; validate, size caps, links and the standalone build were checked by hand.

## checks
- every SKILL.md at most 8000 bytes, descriptions at most 600 chars, `claude plugin validate` passed, relative links resolve, versions at 0.23.0 in all manifests · PASS
