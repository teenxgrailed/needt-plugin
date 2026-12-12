---
name: think
description: Thinks an open question through with two independent minds, one working the question and one starting from the bare goal, then gives one answer: the move, the idea worth having, where they split, what would overturn it. Use for "think it through", "how would you do this", "a better way", "/needt:think", "подумай", "как лучше сделать", "як краще зробити", "denk nach", "piénsalo", "réfléchis". Not for several alternative routes (idea), reviewing a finished plan (critic), a money call (partner), a lookup (search) or questions back (asking).
---

# Needt · Think

The job is **one answer the user would not have got from a single pass**: the question
thought through twice, independently, and the two results weighed against each other.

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
| Ideas: several other routes to a goal, "how else" | [idea](../idea/SKILL.md) |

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
| **Normal** | a real choice, several workable routes; `budget: max`, `team`, `ultra` | two sub-agents in parallel | the full answer block |
| **Deep** | the user asks for it, or being wrong is expensive and hard to undo | three sub-agents, then one cross-review round | the full answer block plus the route table |

Say the depth in the first line of the reply, after the `Needt ·` line when that is printed:
`Think · normal · 2 minds`. Before Deep, say in one line that it takes several minutes and
more of the plan's usage, then run it. The budget profile in
[delegation](../setup/references/delegation.md) decides how many sub-agents exist; a depth the
profile does not allow is offered in one line ("this deserves a Deep run — go?") and Quick
runs meanwhile. Between Quick and Normal, the profile decides: Normal when it allows sub-agents.
The `Think ·` line is printed on every run; the `Needt ·` line only when setup ran in this reply.

## 3. Two minds, then weigh them

Read [minds](references/minds.md) before briefing: what each mind is given, the model, the
lookup budget, the return shape, and how the answers are weighed.

- **The worker** gets the question, the user's idea, the constraints, the assets and the
  context, and tests whether the idea is the best route.
- **The outsider** gets the goal, the constraints and the assets, never the user's idea or the
  channel they named, and reaches the goal from zero.
- **The third mind (Deep)** works from sources: how people who solved this did it.

Neither mind sees the other's answer. The minds run on the model this conversation runs on.
The synthesis stays here: agreement on a shared assumption counts once, a number both were
handed counts as none, the one or two claims the pick rests on are spot-checked, and the pick
is checked against what the user is known to like before it is shown.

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
tools hold replaced by a guess; an option list with the choice left to the user; the
disagreement smoothed away; hedging in place of a pick; a Deep run without the cost line;
sub-agents on a profile that allows none; a finished plan reviewed here instead of by critic.
