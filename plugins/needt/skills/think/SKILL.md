---
name: think
description: Thinks an open question through with two independent minds, one working the question and one starting from the bare goal, then gives one answer with the idea worth having, where the minds disagreed and what would overturn it. Use for "think about this", "think it through", "how would you do this", "what's a better way", "give me ideas", "/needt:think", "/needt:idea", "подумай", "обдумай", "как лучше сделать", "как ещё можно", "накидай идей", "подумай з нуля", "як краще зробити", "denk nach", "wie würdest du das lösen", "piénsalo", "cómo lo harías", "réfléchis", "comment ferais-tu". Not for reviewing a finished plan (critic), a buy/no-buy call with numbers (partner), a lookup (search) or questions back to the user (asking).
---

# Needt · Think

The job is **one answer the user would not have got from a single pass**: the question
thought through twice, independently, and the two results weighed against each other. The
user finishes reading with a move to make and a reason to trust it, plus the idea they did
not ask for but are glad to have.

A single good answer with three paragraphs of hedging is the failure this exists to replace.

## Setup check

No line starting with `Needt ·` in this conversation yet → run [setup](../setup/SKILL.md), print its line first and continue the task in the same reply. Present → reuse it (the budget profile, whether sub-agents exist, the memory it loaded).

## Sister skills

Who owns what and what travels between skills: [skills map](../setup/references/skills-map.md).

Think owns the open question where no plan exists yet: "how should I do X", "what else could
this be", "is there a better way". When the request is one of the following, hand it over
and say so in one line:

| The request is | Owner |
|---|---|
| A written plan to check before launch | [critic](../critic/SKILL.md) |
| A decision that turns on money or the user's own numbers | [partner](../partner/SKILL.md) |
| A fact, a price, "what exists for X" | [search](../search/SKILL.md) |
| The user wants to be questioned until nothing is assumed | [asking](../asking/SKILL.md) |
| A subject to understand | [learn](../learn/SKILL.md) |

Think calls [search](../search/SKILL.md) in Quick mode for a fact an answer rests on,
[youtube](../youtube/SKILL.md) for a link in the question, and [asking](../asking/SKILL.md)
in short mode once, when a missing answer would send both minds the wrong way. The chosen
move goes to [roadmap](../roadmap/SKILL.md) when it spans sessions, else to
[needt](../needt/SKILL.md) as tasks.

## 1. Frame the question

Write down for yourself, from the message, the conversation and the open project (one or two
targeted looks):

- **The goal** — what must be true when this is solved, in one sentence, with a number when
  one fits. This is the outcome the user wants, stripped of the way they proposed to get it.
- **The user's own idea**, if they gave one, kept apart from the goal.
- **The constraints**, each marked `real` (the user said it, or it is a fact: a date, a
  budget, a rule) or `assumed` (implied by the way they framed it). Only an assumed one may be
  dropped by a mind.
- **The assets** — what the user already has that any route could use: an audience, users,
  a product, money, skills. Written neutrally, without the route the user proposed.
- **The user's own numbers the answer turns on** — a price, a user count, a conversion, a
  balance. Read them from the connected tools (Needt, the project, analytics) before briefing.
  One that cannot be read is asked once through asking, or goes into both briefs labelled as
  an assumption and is named as such in the reply.
- **What a great answer changes** — the decision or action this feeds.

## 2. Pick the depth

| Depth | When | How | Output |
|---|---|---|---|
| **Quick** | a question settled in one sitting and easy to undo; `budget: pro`, `unknown`, `other`, or `agents: no` | both passes inline, in order: the goal-only pass first, written down before the user's idea is read again | the answer block, short |
| **Normal** | a real choice, several workable routes; `budget: max`, `team`, `ultra` | two sub-agents in parallel (§3) | the full answer block |
| **Deep** | the user asks for it, or being wrong is expensive and hard to undo | three sub-agents, then one cross-review round (§4) | the full answer block plus the route table |

Say the depth in the first line of the reply, after the `Needt ·` line when that is printed:
`Think · normal · 2 minds`. Before Deep, say in one line that it takes several minutes and
more of the plan's usage, then run it. The budget profile in
[delegation](../setup/references/delegation.md) decides how many sub-agents exist; a depth the
profile does not allow is offered in one line ("this deserves a Deep run — go?") and Quick
runs meanwhile. Between Quick and Normal, the profile decides: Normal when it allows sub-agents.
The `Think ·` line is printed on every run; the `Needt ·` line only when setup ran in this reply.

## 3. Two minds

Independence comes from what each mind is given. Each gets a brief written for it and sees
only that brief; neither sees the other's answer.

- **The worker** gets the question, the user's idea, the constraints, the assets and the
  context. Its task: the best answer to the question, testing whether the user's idea is the
  best route and saying plainly when it is not.
- **The outsider** gets the goal, the constraints and the assets. The user's idea, their
  wording and the channel or method they named are left out of its brief. Its task: reach the
  goal from zero, name two or three different routes including one that drops an `assumed`
  constraint, and pick one.
- **The third mind (Deep)** gets the goal and one instruction: find how people who have
  already solved this did it, and what they wish they had done sooner. It works from sources.

Model: the thinking minds run on the model this conversation runs on, because the value is in
judgment; this is the one exception to delegation's Sonnet default. When the host offers a
stronger model than the session's and the profile is `ultra`, one mind may run on it; name
the model in the `Think ·` line.

Each mind does its own fact lookups, at most 5, only for a number its pick rests on. A lookup
tool that fails is reported in the gap report and the mind goes on with a labelled assumption.

Each brief follows the brief rules in [delegation](../setup/references/delegation.md) and asks
for the same return shape: the pick in one sentence; the reasoning in at most ten lines; the
other routes one line each; the strongest objection; what would make the pick wrong; the first
step; confidence with what it rests on; a gap report (what could not be verified, each looked-up
number with its link and date).

## 4. Weigh them

The synthesis stays in this conversation.

- Where the minds agree, check that they agree for different reasons. Agreement that traces
  to the same assumption counts once; agreement on a number both were handed in the brief
  counts as none, and that number is named in the reply as unverified.
- Spot-check the one or two claims the pick rests on (a price, a rate, a rule) with a lookup
  of your own before the reply; a number that fails the check changes the reasoning, and the
  reply says so.
- Where they disagree, find the fact or the preference that decides it. A fact is looked up
  (search Quick). A preference is settled from the user's memory, or becomes the one open
  decision.
- Take the best part of the losing answer into the winning one when it fits.
- Deep only: each mind receives the other answers without their authors and returns the one
  it would now back and the weakest point of each. One round.

Check the pick against what the user is known to like: the memory setup loaded, the taste
visible in this conversation, the project's own rules. An answer the user would reject on
taste is rewritten before it is shown, and the reply says which preference shaped it.

## 5. Answer

In the user's language, in this order:

1. **The move** — what to do, in one or two lines, applied to their case.
2. **Why this one** — the reasoning in up to five lines.
3. **The idea worth having** — the thing the outsider found that the user did not ask about,
   with its source or the reason it holds.
4. **Where the minds split** — one line per real disagreement and what decided it. The
   strongest objection that survived stays visible here.
5. **What would overturn it** — the fact or result that should make the user change course.
6. **First step** — the smallest action that starts it, done at once when it is reversible
   and the user asked for action.

7. **Not verified** — one line, only when something the pick rests on is an assumption or
   came from a mind unchecked.

Length: Quick up to 12 lines, Normal up to 30, Deep up to 45 plus the table. One objection and
one overturning fact are the limit; more than that is hedging.

Deep adds a table of the routes considered: route, what it wins on, what it costs.
Markers translate into the user's language when the reply is not in English.

End with one line offering to land the move through [needt](../needt/SKILL.md) or
[roadmap](../roadmap/SKILL.md).

## Memory

When the user corrects the answer on taste ("too safe", "we never do X", "I'd always pick
the cheaper one"), save it per [memory](../needt/references/memory.md) as a `preference`,
worded as the standing rule, and report the save in one line. The next run reads it in §1.

## Widgets

With `widgets: yes` (per [widgets](../setup/references/widgets.md)), Deep shows its routes as
one card per route with the picked one marked, and buttons `Go with <route>`,
`Go deeper on <route>` and `Make it tasks`, sent through `sendPrompt`. The `Think ·` line,
the move and the reasoning stay text above the widget. Quick and Normal stay text.

## Failing behaviors

Two minds given the same brief; the outsider told the user's idea; a number the user's own
tools hold replaced by a guess; both minds handed one assumption and their agreement reported
as proof; an answer that lists
options and leaves the choice to the user; agreement reported as proof when both minds leaned
on one assumption; the disagreement smoothed away; hedging in place of a pick; a Deep run
without the cost line; sub-agents on a profile that allows none; a fact from memory where a
lookup was one call away; reviewing a finished plan here instead of handing it to critic.
