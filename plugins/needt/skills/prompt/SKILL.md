---
name: prompt
description: Turns a rough wish into one well-built prompt sized to the task: short, positive, and asks what is unclear first. Use for /needt:prompt, write a prompt, improve this prompt, make a brief, prompt for an agent; RU промпт, промт, улучши промпт, напиши промпт для; UK промпт, покращ промпт, напиши промпт, бриф для агента; DE Prompt schreiben, Prompt verbessern, Prompt erstellen, Briefing für Agent; ES escribe un prompt, mejora este prompt, crea un prompt, brief para agente; FR écris un prompt, améliore ce prompt, rédige un prompt, brief pour agent. Not for doing the task itself.
---

# Needt · Prompt

The user gives a rough wish. You give back **one prompt** a capable model can execute well on
the first try — the user's goal, the right size, nothing that does not change behavior. The failure this kills: a bloated template of rules and bans, or a polished
rewording of the same vague wish.

## Setup check

No line starting with `Needt ·` in this conversation yet → run [setup](../setup/SKILL.md), print its line first and continue the task in the same reply. Present → reuse it (which tools and question mode exist).

## Sister skills

Who owns what and what travels between skills: [skills map](../setup/references/skills-map.md).

- [roadmap](../roadmap/SKILL.md) — a prompt that executes a milestone of a board carries the
  milestone, its evidence rule and the last handoff in `<inputs>`; an agent run that spans
  sessions gets a `use needt:roadmap` stage so the agent reports against the board.
- [critic](../critic/SKILL.md) — **L size only**: short mode on the approach section (§5). Not for S or M,
  not when prompt runs as a step of another skill, not twice on one approach.
- [asking](../asking/SKILL.md) — the round of 1–3 questions in §2.
- [idea](../idea/SKILL.md) — short mode, L only, when the wish names a goal but no approach.
- [search](../search/SKILL.md) — a stage inside the prompt, run by the executor.
- [needt](../needt/SKILL.md) — finished work lands in Needt as tasks.

## 1. Understand the wish

Pull out, from the wish, the chat and the open project (one or two targeted looks at most):

- **Outcome** — what exists or is decided when the task is done.
- **Who runs it** — this chat, a coding agent, a sub-agent, another product (ChatGPT,
  Gemini, Mistral). Unknown → this chat.
- **Context the executor will not have** — the project, stack, what was tried, the user's
  taste. Only what changes the result goes in.
- **Work the task needs** — a search, a video to watch, numbers to run. It becomes a stage of
  the prompt; the executor does it, this skill writes the prompt. A YouTube link goes into
  `<inputs>` as a link with a `use needt:youtube` stage; read it here only when the executor is
  another product that cannot open it.

## 2. Ask

Ask one round of 1–3 clickable questions through [asking](../asking/SKILL.md) in short mode
when any of these is unclear: the outcome, who runs it, or the scope (how big, what is in and
out). Each question has 2–4 options that lead to different prompts, recommended option first,
grounded in the chat and the project. A question the chat already answers is not asked.
Format, length and tone are picked here and named in one line under the prompt, not asked.
All three clear → no questions.

## 3. Keep the user's approach

The prompt carries the approach the user asked for. When a clearly better route exists, say it
in up to three lines under the prompt and build it in only after the user picks it. Ideas the
user did not ask for stay out of the prompt.

## 4. Pick the size

| Size | When | Shape |
|---|---|---|
| **S** (default) | one clear action, little context needed | 2–6 lines of plain prose |
| **M** | a task that needs context, inputs and a defined output | short sections, 10–30 lines |
| **L** | an agent run across stages, long-lived instructions | XML-tagged brief, up to 80 lines |

Pick the smallest size that carries the needed context.

## 5. Build it

Default sections: context and why · goal and done-criteria · inputs · output. Approach, skill
stages (one line each), limits for irreversible steps and a stop line are added only when the
task needs them; parallel work, check and the critic pass are L only. Rules and the cutting
pass: [references/build.md](references/build.md) — read it for M and L. Examples:
[references/structure.md](references/structure.md).

Write positive instructions: what to do, with the reason. Words like MUST, CRITICAL, NEVER in
capitals make current models overreact; plain sentences work better.

Write the prompt in the language the executor should work in — the user's language by
default; English for code agents only if the user's other prompts to them are in English.

## 6. Self-check before delivering

- Colleague test: would a smart newcomer with only this prompt do the right thing?
- Cutting pass from build.md done: no sentence the executor would do anyway, at most two
  negative lines, each guarding an irreversible step.
- Nothing invented about the user's project; assumptions are labelled.
- Skill stages point at skills that exist (check the setup line).

## 7. Deliver

1. The prompt in one fenced code block, ready to paste (L: critic's block above it).
2. Under it, at most three lines: the size and format picked, the assumptions made, and the
   better route from §3 if there is one.
3. The user said to run it (`и запусти`, `go`, `выполни`) → execute it here right after, no button.
4. Otherwise end with a one-click choice (Use prompt · Change something · Copy only; when
   the executor is anything but this chat — a new chat, another agent, another product — Copy
   only comes first), form by setup line: details in
   [references/deliver.md](references/deliver.md) — read it before ending the reply.

A user's own prompt to improve: keep their intent and voice, run the cutting pass on it, show
the improved version, list the 2–4 changes that matter, end with the same choice. A change to
a prompt already delivered: give the replacement blocks only, one full copy once they say they
will paste it.

## Grounding

The recommendation inside the prompt comes from the conversation and the open project, not a
generic default: if the open project is a shop app and the wish is about promotion, the prompt
assumes that shop's promotion unless the user said otherwise. Scratch paths, session ids and
other ephemeral details go into the prompt only when the executor is this same session.

## Widgets

With `widgets: yes` in the setup line (per [widgets](../setup/references/widgets.md)), the only
widget here is the three-button choice in §7 step 4, and only when `questions: text`;
`AskUserQuestion` stays first when it exists, and the reply never carries both. The prompt
itself is always a fenced code block, never inside a widget — the user pastes it. With
`widgets: no`, §7 applies unchanged.

## Failing behaviors

A questionnaire instead of a prompt; doing the task's research or reading inside this skill when the executor can; rules and bans the executor would follow anyway; ideas the user did not ask for built into the prompt; a template with empty placeholders; a giant prompt for a
small task; generic best-practice filler; losing the user's actual goal while polishing
wording; referencing Needt skills in a prompt meant for another product; inventing facts
about the project; running the prompt when the user only asked for it; the prompt inside a widget; two choice systems in one reply.
