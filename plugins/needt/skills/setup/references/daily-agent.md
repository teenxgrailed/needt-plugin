# Daily agent

The person's own AI visits Needt once a day as a scheduled task, tidies overdue, undated and
stuck tasks, and leaves a run report. Needt shows its health (waiting, green, yellow, red).

## Offer and status

Once per conversation, right after setup reads memory, call
`needt_daily_agent` (skip silently if the tool is not listed). Not set up: offer it in
one line — "your AI can visit Needt every morning, tidy overdue and stuck tasks and leave a
report; set it up?". On yes: `needt_daily_agent_setup` with the time they name (default
07:00), then `needt_daily_agent` with `include: ["prompt"]`, and give the prompt plus the
steps for this host from `setup`. The user schedules it themselves; on a host whose entry
has `mcpInScheduledRuns: false`, say that scheduled runs may not reach Needt and suggest a
test run. Set up and `health` yellow or red: one line with its `reason`. Green: say nothing.
Never set it up without a yes.

## What the agent can and cannot see

A scheduled run cannot read the person's other chats (Claude scheduled tasks have no chat
search, checked 19.12.26). It sees only Needt, the AI's memory and, read-only, mail and
calendar when they are connected. It marks a task done only on evidence (a note in the task, a
merged pull request, a sent email, a meeting that took place); everything else goes to
`toConfirm` in its report. So every chat writes what matters into Needt as it happens: see
needt's [memory](../../needt/references/memory.md), section "For the daily agent".

## Claude steps (checked 19.12.26)

1. Connect Needt: claude.ai/customize/connectors → Add → Custom → Web.
2. Scheduled → New → Set up manually; leave Repository empty, so the task keeps Claude's memory.
3. Paste the prompt, trigger Daily at the chosen time, model Sonnet (Opus for thorough runs).
4. Mode Auto; Advanced settings → Connectors: Needt on, not "Always ask".
5. Run now once; the status turns green after the first finished run.
