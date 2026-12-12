---
name: idea
description: Invents the alternative. States the goal in one line, builds routes from zero without reading the current plan, one mind generating 3–5 different approaches and a second picking the best for this person and trying to break each; the plan is compared only at the end. Use for "give me ideas", "other ways to do this", "how else", "/needt:idea", "накидай идей", "как можно по-другому", "накидай ідей", "як інакше", "andere Ideen", "dame ideas", "otras formas", "donne-moi des idées". Not for reviewing a plan (critic), one answer (think) or a money call (partner).
---

# Needt · Idea

The job is **the better route the user did not think of**: the goal reached from zero, several
genuinely different ways, the one that fits this person picked and attacked before it is shown.
Critic reviews a plan; idea invents the alternative. Think gives one answer; idea gives
several routes and the pick.

## Setup check

No line starting with `Needt ·` in this conversation yet → run [setup](../setup/SKILL.md), print its line first and continue the task in the same reply. Present → reuse it (the budget profile, whether sub-agents exist, the memory it loaded).

## Sister skills

Who owns what and what travels between skills: [skills map](../setup/references/skills-map.md).

| The request is | Owner |
|---|---|
| A written plan to check before launch | [critic](../critic/SKILL.md) |
| One answer to an open question ("how would you do X") | [think](../think/SKILL.md) |
| A call that turns on money or the user's numbers | [partner](../partner/SKILL.md) |
| A fact, a price, "what exists for X" | [search](../search/SKILL.md) |

Hand over in one line. Idea calls [search](../search/SKILL.md) Quick for a fact the pick rests
on, [youtube](../youtube/SKILL.md) for a link, [asking](../asking/SKILL.md) short once when the
goal is ambiguous in a way that would change the approaches.

## Short mode

[partner](../partner/SKILL.md), [search](../search/SKILL.md) and [prompt](../prompt/SKILL.md)
call idea once per question when 3+ options on the table share one mechanism. Then: heading
`Idea · short`, both passes inline, the best and two alternatives one line each, control back
to the caller. No plan comparison, no offer, no Needt write. Idea is a leaf: it never calls
critic, think or the skill that called it.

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

Print the heading `Idea · normal · 2 minds` (or `Idea · inline`) after any `Needt ·` line,
then `Goal: …` in one line, before any sub-agent starts.

## 2. Two minds

| Depth | When | How |
|---|---|---|
| **Inline** | `budget: pro`, `other`, `agents: no`, short mode | both passes here, the Generator's list fixed before the context is used (weaker independence); Normal offered in one line |
| **Normal** | `agents: yes` with `budget: max`, `team`, `ultra` or `unknown` | sub-agents as below; two minds are this skill's design, so `unknown` runs them |

Read [minds](references/minds.md) before briefing. Independence lives in the briefs.

- **A · Generator** gets the goal, real constraints and assets. Never the plan, the user's
  wording or preferences. Returns 3–5 approaches that differ in mechanism, at least one
  non-obvious.
- **B · Breaker** holds everything about this person. Message 1 starts A and B's fit test
  (what this person cannot or will not do) in parallel. Message 2 starts a fresh Breaker with
  the fit test and A's list pasted in: it breaks each approach for this person and picks.

## 3. Weigh

The synthesis stays here. Spot-check the one or two claims the pick rests on yourself; a
failed check changes the pick and the reply says so. An approach broken for a reason that
holds is out; alternatives are survivors only. Fewer than 2 survivors → one more Generator
round with the kill reasons as constraints; still none → say so. Fold the best part of a loser
into the pick. Check the pick against the user's known taste and say which preference shaped it.

## 4. Only now, the plan

The plan is the user's message or attachment, else the project's board or plan page, else
none. Steps that serve the pick are kept; steps that only serve the old route are named.
None → `Keep from your plan: no plan given.`

## 5. Answer

The final message opens with the `Needt ·` line when this conversation has none yet, then the
heading and the `Goal:` line again (text between tool calls can be lost), then, in the
user's language, up to 20 lines:

1. **Best** — `1.` the approach and why it wins for this person, one line.
2. **Alternatives** — `2.`–`4.`, one line each: what it wins on, why not first.
3. **Keep from your plan** — what survives, what goes.
4. **Breaks if** — the strongest surviving objection and the cheapest test that proves the
   pick wrong.
5. **First step** — the smallest action that starts it.
6. **Not verified** — one line, only when the pick rests on an assumption.

Markers translate. Last line, with the connector: `Pick 1–N to save it in Needt`; without:
the same, as a block to paste. "None of these" or "go deeper" → a new Generator round
excluding what was shown.

## 6. Land only on a pick

Nothing goes into Needt before the user picks. On a pick, through [needt](../needt/SKILL.md):
`needt_create_idea` (no date; a short title; notes with the approach, why, first step, the
test and the Breaker's note; `projectId` when known). "Start now" → the first step as a task
instead; a route that spans sessions → [roadmap](../roadmap/SKILL.md). The pick was already
attacked here, so critic does not run on it again. No connector or a failed call → a block
to paste, said once. Never "saved" without a successful call.

## Memory

A taste correction ("too safe", "never paid ads") is saved per
[memory](../needt/references/memory.md) as a `preference`, reported in one line.

## Widgets

With `widgets: yes` (per [widgets](../setup/references/widgets.md)): one card per approach,
the best marked, buttons `Pick <n>`, `Go deeper`, through `sendPrompt`. The heading, goal and
Keep lines stay text.

## Failing behaviors

The plan read before the goal; the Generator told the plan or preferences; five variants of
one channel; no non-obvious approach; a menu with no pick; a broken approach shown as an
alternative; a Needt write before a pick; "saved" without a call; reviewing a plan instead of
handing it to critic; more than 5 approaches.
