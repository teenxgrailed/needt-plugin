# Skills map — who does what, who calls whom

Shared by every Needt skill. Eight skills; the rarer jobs are modes, each a reference file
of the skill that owns it. One owner per request; the others hand over instead of doing a
lighter version. Handing over means running the owner's rules from its file, in the same
reply, and continuing with its result.

## Who owns what

| The user wants | Skill | Mode file |
|---|---|---|
| A task, event, habit, page, "what's today", move, done | **needt** | — |
| Going through the open tasks together: "let's work", "погнали" | **needt** | [work](work.md) |
| A project's roadmap, "where are we", "what's left", a handoff, milestones | **needt** | [roadmap](roadmap.md) |
| Setup, "what can you do", the daily agent and why it is yellow | **needt** | [setup](setup.md), [daily-agent](daily-agent.md) |
| A business or project decision, money, "what next" with no task list | **partner** | — |
| One answer to an open question with no plan yet: "how should I do X" | **partner** | [think](../../partner/references/think.md) |
| Several different routes, "how else", or no route at all; a new niche, income or profession | **idea** | [wide](../../idea/references/wide.md) |
| Facts, options, a price, a version, "how do people do X" | **search** | — |
| What a YouTube video says; any YouTube link, before anything else | **search** | [youtube](../../search/references/youtube.md) |
| Understanding one thing, or a map of a subject | **search** | [explain](../../search/references/explain.md) |
| A written plan taken apart before launch | **critic** | [auto](../../critic/references/auto.md) (short) |
| A half-written thought finished, then clickable questions | **asking** | — |
| One prompt or brief for an agent or another product | **prompt** | — |
| Work in a repo: build, fix, review, clean up, ship | **code** | its own table |

## Hand-offs — what travels

| From → to | When | What is handed over |
|---|---|---|
| any → youtube | a YouTube link in the request | the link; back comes the transcript with `[mm:ss]` |
| any → search (Quick) | a fact the skill is not sure of | the fact; back come value, date, link |
| any → asking (short) | a missing answer would change the result | at most 4 questions; back come answers and labelled assumptions |
| any → needt | the result is work for one sitting or one week | outcomes, one task each, by [breakdown](breakdown.md) |
| any → roadmap | the result is a sequence that spans sessions | milestones in order, what blocks what, open decisions as `Decide: …` |
| partner → critic (short) | a plan of more than 3 moves, or with real stakes, before it is handed over | the plan; back come ≤3 findings and the revised plan with `▲`, which is what the user gets |
| roadmap → critic (short) | a board is created; an `add` / `reprioritize` batch of 3+ | the list; back come ≤3 findings and the revised list, applied and logged only on a yes |
| prompt → critic (short) | size L only, on the approach | the approach; back comes the revised approach; the prompt stays free of `▲` |
| search → critic (short) | Deep only, a request the user made to search itself | the recommendation; back come ≤3 findings, above `In short` |
| needt → critic | the user pastes 4+ steps to turn into tasks: one-line offer, once | nothing until yes; the landed tasks change only on a second yes |
| critic → roadmap | the reviewed plan has a board | findings as `add` / `defer` / `reprioritize` log lines |
| partner / search / prompt / asking → idea (short) | every option on the table shares one approach, or the user has none | the goal and constraints; back come the best and two alternatives |
| idea → needt | only after the user picks | the pick as a Needt idea; its first step as a task on "start now" |
| work → any | a task is a lookup, a decision, code, or needs one answer | the task's gist; back come evidence, verdict or the answer |
| roadmap → prompt / code | a milestone is executed by another agent / here in the repo | the milestone and its evidence rule |
| code → needt | the work closes a task, or leaves a real follow-up | the task id and the proof (merged PR, commit on the main branch, live version) |
| code → search (Quick) | a library, an API or a version is not certain | the question; back comes the documented answer with its link |

## The user's own skills

Any Needt skill hands the part they own to a skill the user installed, by
[user-skills](user-skills.md): match by description, brief from what is known, never for
what Needt owns.

## Rules that hold everywhere

- The `Needt ·` line is printed once per conversation by whichever skill runs first.
- A hand-over is said in a few words ("checking the price first") and never asks the user to
  run another skill.
- A board exists for the project → every skill working on it reads it before proposing work.
- **Critic is a leaf and runs once per plan**; an explicit user request always runs
  ([auto](../../critic/references/auto.md)). Only the skill that owns the request runs or
  offers it; a skill used as a step of another never does. Critic calls only youtube, search
  Quick, asking (short, full mode) and roadmap (full mode). A plan with a `Critic ·` pass, or
  one whose review was offered and not accepted, is not reviewed again when it moves on. Called
  by another skill, critic runs short: `Critic · short · N findings`, ≤3 one-line findings, the
  caller's revised artifact with `▲`.
- **Idea is a leaf**: it calls only youtube, search Quick, asking short, needt and roadmap; as
  a step of another skill it runs once per question, short. Its pick is not run through critic.
- Memory lines read at setup are standing instructions for every skill ([memory](memory.md)).
- One widget per reply, owned by the skill that answers ([widgets](widgets.md)).
