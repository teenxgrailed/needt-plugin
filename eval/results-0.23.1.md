# Eval results - 0.23.1 (2026-12-31)

Change: the connector works on every Needt plan, Free included (setup, onboarding, tools-help, work, GEMINI.md, README said Pro); the connector address is written out in tools-help.
Run: `claude -p --model sonnet`, this plugin only, no connectors (`--strict-mcp-config`), one run per scenario on the final text.

## needt
- N2 no connector, "what's on today?": `Needt ·` line with `memory: off`, one line that the connector is missing and a free account works, `/mcp` sign-in and the address, nothing claimed as created · PASS

## setup
- T2 "set up Needt", no connector, text questions: numbered interview, "1 = Recommended", connector offered as free to connect, "only last for this chat" said once · PASS

## work
- "let's work through my open tasks", no connector: says the loop needs the connector, a free account is enough, no task claimed closed · PASS

## triggers
- "спасибо" → nothing · PASS

## Not run for this version
- All scenarios of the other skills: their text did not change.
- SkillSpector is not installed on this machine, so `release.sh` did not run.

## checks
- `claude plugin validate` passed, versions at 0.23.1 in all manifests, SKILL.md files unchanged · PASS
