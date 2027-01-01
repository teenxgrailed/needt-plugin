# Eval results - 0.24.0 (not released, 2027-01-01)

Change: the descriptions of needt, partner, search, code and asking name their own requests instead of bare words ("add", "think", "explain", "move it"). Skill bodies and references are unchanged. README, icon, privacy link and changelog file are packaging.
Run: `eval/run-triggers.py`, `claude -p --model sonnet`, this plugin only, no connectors, one turn per phrase.

## triggers
| Phrases | 0.23.1 | 0.24.0 |
|---|---|---|
| own, 55 phrases × 3 | 161/165 | 160/165 |
| everyday requests, 30 × 2, no skill should load | 60/60 | 60/60 |
| near misses, 30 × 2, no skill should load | 59/60 | 60/60 |

- Own phrases load their skill as often as before · PASS
- Requests that are not ours are left alone · PASS

Missed in 0.24.0: "what can you do?" (2 of 3; 1 of 3 before), "add rate limiting to the API in this repo" (2 of 3; 0 of 3 before), "what next for my photo business?" (1 of 3). Fixed on the way: "what's the best next move for my shop this month?" (0 of 3 before, 3 of 3 now).
The runs have no other skills installed, so this does not show how the plugin behaves next to other plugins.

## Not run for this version
- The scenarios of `eval/scenarios.md`: no skill body changed.
- SkillSpector is not installed on this machine, so `release.sh` did not run.

## checks
- `claude plugin validate` passes for the plugin and the marketplace, with no directory warnings (0.23.1 had two: icon, privacy link) · PASS
