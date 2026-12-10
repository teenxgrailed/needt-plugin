# Building the prompt — section details

Read when writing an M or L prompt (SKILL.md §5). Examples: [structure.md](structure.md).

## Default sections (S and M)

1. **Context and why** — the situation, the project, who it is for, why the task exists now.
   The executor generalizes from the reason far better than from rules, so one sentence of
   why replaces several rules.
2. **Goal and done-criteria** — the outcome, and how anyone can tell it is done.
3. **Inputs** — data, files, links, previous findings, each in its own XML tag, long material
   at the top and the request after it.
4. **Output** — format, length, language, where it goes. A deliverable the user will want
   later goes to a place they can open (a project folder, Drive, a doc).

## Added only when the task needs it

- **Approach** — only when the user chose a direction, or the obvious route is wrong. Steps
  only where order matters.
- **Skill stages** (executor is Claude with this plugin) — one line each, naming the skill and
  the question: `use needt:search — which CRM fits a 3-person shop`. The skill carries its own
  rules, so the prompt never restates them. For another product, one plain sentence that does
  the same job ([structure.md](structure.md), portable version).
- **The user's own skills** — one line naming the skill as the catalog lists it, per
  [user-skills](../../setup/references/user-skills.md).
- **Limits** — only for irreversible steps: sending, paying, publishing, deleting. Write the
  wanted behavior ("show me the draft before sending"), not a list of bans. Everything
  reversible the executor decides on its own.
- **Stop line** — one sentence when the executor tends to overreach: "When the outcome
  exists, stop and report." Replaces any list of things not to add.

## L only

- **Parallel work** — which stages are independent and may run as sub-agents, per
  [delegation](../../setup/references/delegation.md).
- **Check** — how the executor verifies its result before handing it over.
- **Critic on the approach** — before writing the rest, hand the approach to
  [critic](../../critic/SKILL.md) in short mode ([auto](../../critic/references/auto.md)). Its
  `Critic · short · N findings` block opens the reply above the code block; the prompt gets the
  revised approach clean, without `▲`. Critic's `Open:` line becomes a labelled assumption.
  Skip when prompt runs as a step of another skill, when the approach already holds a
  `Critic ·` pass, or on an edit that does not change the approach.

## Cutting pass (every size)

Read the draft line by line and delete:

- a sentence the executor would do anyway (be thorough, think step by step, use good judgment,
  write clearly, cite sources when researching);
- a ban that has a positive twin — keep the positive sentence only;
- a fact the executor will see in its own environment (file contents, tool lists);
- a detail from this chat that does not change the result.

What is left: at most two lines with a negative instruction, and each one guards something
irreversible.
