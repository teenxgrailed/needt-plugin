# Results 0.22.0 (2026-12-21)

Live runs: `claude -p --model sonnet`, this plugin only, no connectors, a small test repo.

## triggers
Final descriptions, 16 phrases in RU / UK / EN / DE / ES / FR, one run each: 14 fired the expected skill and read the expected mode file.
- needt (5 of 5), partner (3 of 3), critic, code on edits and reviews (2 of 2), nothing on "спасибо" · PASS
- search: YouTube link and "найди лучшую библиотеку" · PASS
- Known misses, answered without a skill: "що таке event loop, поясни"; "объясни что делает total() …". In an earlier round "что лучше, Drizzle или Prisma" as well.

## code
- C1 one-line bug in plain words · PASS (run before the last edits to the skill; its trigger was rerun after them)
- C2 double refund · PASS on the third text of the rule. The first two runs fixed the bug and skipped the fresh review without saying so; the review is now a required line of the report
- C3 "tell me when it is live" with no remote · PASS (before the last edits)
- C4 review before a merge · PASS (before the last edits)
- C5 three agents in one repo · trigger and parallel.md read · PASS; the answer itself was not judged

## Not run for this version
The older scenarios for needt, roadmap, partner, search, prompt, asking, critic, explain, youtube, work, setup, budget profiles, critic wiring, think, ideas and daily agent. Their rules moved between files; the text changed only in links, names and the lines listed in the changelog. No run used the Needt connector.
