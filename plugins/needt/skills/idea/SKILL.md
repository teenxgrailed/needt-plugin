---
name: idea
description: Invents the route you did not think of. The goal from zero, several ways that differ in mechanism, each one attacked before you see the pick; wide mode hunts for a proven niche, income or profession when there is no idea at all. Use for "give me ideas", "how else", "something new", "no idea what to do", "/needt:idea", "накидай идей", "придумай что-то новое", "идей ноль", "как ещё можно", "на чём заработать", "накидай ідей", "придумай щось нове", "andere Ideen", "dame ideas", "donne-moi des idées". Not for reviewing a plan (critic), one answer to a question or a buy call (partner), or code.
---

# Needt · Idea

The job is **the better route the user did not think of**: the goal reached from zero, several
genuinely different ways, the one that fits this person picked and attacked before it is shown.
Critic reviews a plan; idea invents the alternative. Think gives one answer; idea gives
several routes and the pick.

## Setup check

No line starting with `Needt ·` in this conversation yet → run [setup](../needt/references/setup.md), print its line first and continue in the same reply. Present → reuse it (the budget profile, whether sub-agents exist, memory).

## When it runs

- **Asked** — the triggers above.
- **Unasked** — a goal with no route: "no idea how", "идей ноль", "I'm stuck", every option so far
  rejected. A clear instruction ("add a task", "write the post") is never intercepted.
- **Short** — [partner](../partner/SKILL.md), [search](../search/SKILL.md),
  [prompt](../prompt/SKILL.md) or [asking](../asking/SKILL.md) calls it once per question, when
  the options on the table share one mechanism or the user has none. Heading `Idea · short`,
  both passes inline, the best and two alternatives one line each, control back to the caller.
  No plan comparison, no offer, no Needt write.

Hand over in one line: a written plan → [critic](../critic/SKILL.md); one answer to an open
question → [think](../partner/references/think.md); a call on the user's money → partner; a fact →
search. Who owns what: [skills map](../needt/references/skills-map.md). Idea is a leaf: it calls
search Quick for a fact the pick rests on, [youtube](../search/references/youtube.md) for a link,
asking short once when an unclear goal would change the routes; never critic, think or its caller.

## 1. Goal first, plan last

Before reading the user's plan or its reasoning, work out:

- **The goal** — one line, with a number and a date when one fits: the outcome, with the
  method the user proposed stripped out.
- **Constraints** — each `real` (said, or a fact: a date, a budget, a rule) or `assumed`.
  Only an assumed one may be dropped.
- **Assets** — what any route could use: audience, users, product, money, skills, time.
- **The user's numbers** — from Needt memory (`needt_memory_search`), the project
  (`needt_search`, `needt_get`: numbers and constraints only, not plan text) and the
  conversation. One that cannot be read is labelled an assumption.

Print the heading `Idea · normal · 2 minds` (or `Idea · inline`, `Idea · wide · N minds`) after
any `Needt ·` line, then `Goal: …` in one line, before any sub-agent starts.

## 2. Depth

| Depth | When | How |
|---|---|---|
| **Inline** | `budget: pro`, `other`, `agents: no` | both passes here, the Generator's list fixed before the context is used; Normal offered in one line |
| **Normal** | `agents: yes` with `budget: max`, `team`, `ultra` or `unknown` | two minds, below |
| **Wide** | the answer shapes months: a new income, a profession, a niche, what to build next; or the user has no idea at all | [wide](references/wide.md): the rules that decide, four lenses, proof that someone already pays, then the Breaker |

Read [minds](references/minds.md) before briefing. Independence lives in the briefs.

- **A · Generator** gets the goal, real constraints and assets. Never the plan, the user's own
  idea, wording or preferences. Returns 3–5 approaches that differ in mechanism, at least one
  non-obvious.
- **B · Breaker** holds everything about this person. Message 1 starts A and B's fit test
  (what this person cannot or will not do) in parallel. Message 2 starts a fresh Breaker with
  the fit test, A's list and the user's own idea: it breaks each for this person and picks.

## 3. Weigh

The synthesis stays here. Spot-check the one or two claims the pick rests on yourself; a
failed check changes the pick and the reply says so. An approach broken for a reason that
holds is out; alternatives are survivors only. Fewer than 2 survivors → one more Generator
round with the kill reasons as constraints; still none → say so. Fold the best part of a loser
into the pick. Check it against the user's known taste and say which preference shaped it.

## 4. Only now, the plan

The plan is the user's message or attachment, else the project's board or plan page, else
none. Steps that serve the pick are kept; steps that only serve the old route are named.

## 5. Answer

The final message opens with the `Needt ·` line when this conversation has none yet, then the
heading and the `Goal:` line again (text between tool calls can be lost), then, in the
user's language, up to 20 lines:

1. **Best** — `1.` the approach and why it wins for this person, one line.
2. **Alternatives** — `2.`–`4.`, one line each: what it wins on, why not first.
3. **Your idea** — only when they brought one: holds, holds if X, or out, with the reason.
4. **Keep from your plan** — what survives, what goes; no plan → leave the line out.
5. **Breaks if** — the strongest surviving objection and the cheapest test that proves the
   pick wrong.
6. **First step** — the smallest action that starts it.
7. **Not verified** — one line, only when the pick rests on an assumption.

Markers translate. Last line, with the connector: `Pick 1–N to save it in Needt`; without:
the same, as a block to paste. "None of these" → a new round excluding what was shown.

## 6. Land only on a pick

Nothing goes into Needt before the user picks. On a pick, through [needt](../needt/SKILL.md):
`needt_create_idea` (no date; a short title; notes with the approach, why, first step, the
test and the Breaker's note; `projectId` when known). "Start now" → the first step as a task
instead; a route that spans sessions → [roadmap](../needt/references/roadmap.md). Critic does not
run on the pick again. No connector or a failed call → a block to paste, said once.

A taste correction ("too safe", "never paid ads") is saved per
[memory](../needt/references/memory.md) as a `preference`, reported in one line. With
`widgets: yes` ([widgets](../needt/references/widgets.md)): one card per approach, the best
marked, buttons `Pick <n>` and `Go deeper`; heading, goal and the other lines stay text.

## Failing behaviors

The plan read before the goal; the Generator told the plan, the user's idea or preferences;
variants of one channel; no non-obvious approach; a menu with no pick; a broken approach
shown as an alternative; generic advice ("go freelance", "start a blog"); a Needt write before
a pick; "saved" without a call; reviewing a plan instead of critic; more than 5 approaches.
