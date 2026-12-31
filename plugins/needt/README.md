# Needt

**Think together. Write the right prompt. Find the good stuff.**

## Skills

| Skill | Command | Purpose |
|---|---|---|
| Needt · Main | `/needt:needt` | Works your planner through the Needt connector: tasks, plans broken into tasks, today/next, reschedule, done, events, habits, pages, mail read into tasks, memory. Fires on its own on planner intents in EN/RU/UK/DE/ES/FR |
| Partner | `/needt:partner` | Main skill #2: a partner in everything — plans, moves, decisions, money. Uses every other skill and every tool the host exposes, does the work instead of advising, lands it in Needt |
| Idea | `/needt:idea` | Invents the route you did not think of: the goal from zero, ways that differ in mechanism, each one attacked before you see the pick; wide mode finds a proven niche, income or profession when there is no idea at all |
| Prompt | `/needt:prompt` | Turns a rough wish into one prompt sized to the task, with ideas and Needt skill stages built in |
| Search | `/needt:search` | Researcher that finds the non-obvious good option for your project — wide then narrow, mixed sources, verified, cited |
| Asking | `/needt:asking` | Finishes your half-written thought, then clickable questions with one unasked-for idea each and the hole it sees in the plan; fires on ideas and trailing-off messages too |
| Critic | `/needt:critic` | Reviews a plan before launch from scratch: Problem → Solution → Cost → Confidence, then the revised plan |
| Code | `/needt:code` | Work in a repo from request to proven result: build, fix, review, clean up, ship, and parallel agents, with ceremony sized to the risk |

The rarer jobs are modes, each a reference file read only when needed: work, roadmap and setup in `needt`; think in `partner`; wide in `idea`; YouTube and explain in `search`.

Every skill looks for the `Needt ·` readiness line in the conversation first (it is reprinted only after the plan or memory changes). If it is
missing, the skill runs the short setup check, prints the line and continues the task in the
same reply — setup never blocks work.

The plugin is free (MIT) and works in any language: fixed markers
such as `Needt ·` and `Search ·` stay as they are, everything else follows the user's language.

The main skill acts on its own on anything reversible (create, move, complete, schedule);
deleting and anything that leaves Needt ask first. Other skills finish in chat and hand the
result to the main skill to land in Needt.

**Memory.** The plugin saves preferences, "never do X" rules, goals and project facts on its
own and reports each in one `Saved:` line. It writes through `needt_remember` when the connector
offers it, otherwise to a "Needt · Memory" page in Needt, otherwise keeps it in the chat only.
Setup reads memory once per conversation and shows the count as `memory: n` in the `Needt ·`
line. Rules: `skills/needt/references/memory.md`.

**How the skills call each other.** One skill owns each kind of request and the others
hand over to it in the same reply — a YouTube link or an unsure fact goes to search, a missing answer to asking (short), tasks and
roadmaps to needt, work in a repo to code. The table of owners and hand-offs: `skills/needt/references/skills-map.md`.

**Your own skills.** Setup counts the other skills in the host catalog (`skills: n`), and
every Needt skill hands the part they own to them — a deck to your pptx skill, a deploy to your
runbook, a campaign to your marketing skill — matched by description, briefed from what is
known, delivered in the Needt skill's voice. Rules: `skills/needt/references/user-skills.md`.

**Widgets.** Where the host renders chat widgets (Claude Desktop's `visualize` tool), the
readiness line says `widgets: yes` and skills show what has a shape — today's list with Done
buttons, option cards, money metrics, finding cards, a mechanism diagram — as a widget, with the
same answer in text everywhere else. Rules: `skills/needt/references/widgets.md`.

**Sub-agents.** Skills run independent sweeps (searches, transcript reading, extraction) in
parallel sub-agents on a cheaper model, following `skills/needt/references/delegation.md`.
The main model keeps synthesis and decisions.

Skills call each other through relative links (`../search/SKILL.md`), so the package works
wherever the host can read skill files. Marketing and Small Business are optional external
plugins that Partner uses when present. No MCP servers, hooks, schedulers or agents are bundled; the only script is the
YouTube transcript fetcher in `search` (Python standard library + `yt-dlp`).

**Required and optional tools.** The Needt connector is required for the main skill and for
memory; without it they fall back to text in the chat. Everything else — web search, YouTube
transcripts, X, GitHub, Marketing, Small Business — is optional; setup lists what is missing on
first run with free options and a link or one command for each.

## Install in Claude

Claude Code, one step:

```
/plugin install needt --marketplace teenxgrailed/needt-plugin
```

Customize > Plugins > upload `needt.plugin`. Local test without installing:

```sh
claude --plugin-dir /absolute/path/to/needt
```

First run: connect the Needt connector (Customize > Connectors), then say anything planner-like
or "set up Needt". Setup onboards once and records "set up" in memory so it does not repeat.

## ChatGPT and Codex

The root `plugin.json` carries the portable manifest with the OpenAI interface extension.
Upload flows differ between hosts; a valid package does not prove an account has an upload
control. Not submitted to any public directory; do not present it as an official Anthropic or
OpenAI plugin.

## Data and limits

Installing Needt connects no accounts and authorizes no messages, orders, spending,
publication or scheduled sends. No telemetry. Memory lives in your Needt account (or only in the
conversation without the connector); the plugin keeps no copy of its own. No business outcome is guaranteed; final decisions stay with the user.

## Changelog

0.23.1 (2026-12-31)

- Fixed: setup, onboarding and the docs said the Needt connector needs Needt Pro. It works on every plan, Free included.
- The connector address is written out in setup, so nobody has to look for it in the app.

0.23.0 (2026-12-30)

- `idea` is a skill of its own again (`/needt:idea`); in 0.22.0 it was a file inside partner and the command was gone. "give me ideas", "how else" and "накидай идей" go to it, partner keeps decisions and one-answer questions.
- New wide mode for a direction instead of a variant: a new income, a profession, a niche, or no idea at all. The rules that decide (permits, tax, benefits) come first, four generators look through four different lenses, every route needs proof that someone already pays, and a fresh Breaker attacks the last five.
- It offers itself when there is a goal and no route ("no idea how", "идей ноль"), and asking calls it when the answer to a route question is "no idea".
- Your own idea is kept away from the generators, judged beside the others and gets its own line: holds, holds if, or out.

0.22.0 (2026-12-21)

- New `code` (`/needt:code`): work in a repo from request to proven result. Ceremony sized to the risk (S / M / L); a bug is seen failing before it is fixed; the request and the code quality are reviewed separately; "merged", "deployed" and "live" each need their own proof; one writer per file and one heavy command at a time when several agents share a machine.
- 13 skills became 7: needt, partner, search, critic, asking, prompt, code. The rest are modes read on demand: work, roadmap and setup in needt; think and ideas in partner; YouTube and explain in search. Hosts share one small budget for all skill descriptions, so fewer descriptions leave more room for yours.
- **Changed commands:** `/needt:work`, `/needt:roadmap`, `/needt:setup`, `/needt:think`, `/needt:idea`, `/needt:youtube` and `/needt:learn` no longer exist. Say the same thing in words ("let's work", "where are we", a YouTube link), or name the parent skill.
- Fixed: the prompt skill's description was not valid YAML.

- roadmap: the milestone tasks of a new board are created with `milestone: true` and `roadmapOrder`, so the Needt app shows the board as a Roadmap timeline (stages in order, "where we are" from the last handoff, close a stage when its steps are done). Boards made earlier can be turned into stages with "Make all stages" in the app. Needs the Needt Roadmap (`project_roadmap`), which is on for the owner only for now.

- asking: opens with 1–2 "I understood you as:" lines that finish a half-written thought; every question carries one " (idea)" option the user did not name; every round ends with the hole the model sees in the plan and ways to close it; the skill now offers itself on ideas, plans and trailing-off messages, not only on "grill me". Widget and text fallbacks moved to `skills/asking/references/fallbacks.md`.

0.21.0 (2026-12-19)

- Daily agent: the person's own AI visits Needt once a day as a scheduled task and leaves a run report; Needt shows its health. Setup offers it once, says one line when it turns yellow or red, and stays silent when green.
- The agent cannot read your chats, so every chat now writes what matters into Needt as it happens: finished work closed (or the proof added to the task), decisions to memory or the project page, unfinished work as a task with its next step.
- The agent closes tasks only on evidence (a note, a merged PR, a sent email, a meeting that took place); the rest comes back as "to confirm".

0.20.0 (2026-12-12)

- New `idea` ("Needt · Idea"): invents the alternative where critic reviews the plan. The goal comes first in one line; a Generator builds 3–5 approaches that differ in mechanism (one non-obvious) without seeing your plan; a Breaker, holding your constraints and memory, tries to break each one for you and picks. Only then is your plan compared: what to keep. Inline on Pro, two sub-agents on Max and up.
- Nothing lands before you pick; the pick is saved with `needt_create_idea` (first step as a task on "start now", a board when it spans sessions).
- `/needt:idea`, "give me ideas" and "накидай идей" move from think to idea; think keeps one-answer questions. Partner, search and prompt (L) call idea in a short mode when every option on the table shares one approach.
- All four manifests now carry the same version (two were left at 0.17.0).

0.19.0 (2026-12-12)

- New `think` ("Needt · Think", also answers to `/needt:idea`): an open question with no plan yet is thought through by two independent minds. The worker gets your question and your idea; the outsider gets only the goal and starts from zero. You get one answer: the move, the idea worth having, where the minds split, what would overturn it, the first step.
- Three depths: Quick (inline, no sub-agents, the default on Pro), Normal (two sub-agents), Deep (three, plus one cross-review round without authors and a route table; says what it costs first). The minds run on the model your conversation runs on.
- A written plan still goes to critic, a call on money to partner; think hands those over in one line.

0.17.0 (2026-11-23)

- Critic now runs on its own at the right moment, in a new **short mode**: a `Critic · short · N findings` line, at most 3 one-line findings (problem → solution · cost · confidence), then your plan revised with `▲`. No summary, no cards, no lookups, no questions. Partner runs it before handing over a plan of more than 3 moves (or one with real stakes); roadmap on a new board's milestones and before an add/reprioritize batch of 3 or more; prompt on the approach of an L-size prompt; search Deep on its recommendation. The main skill only offers it, once, when you paste a plan of 4+ steps to turn into tasks.
- No loops, no double passes: critic is a leaf (it never triggers a skill that calls it back), only the skill that owns your request runs or offers it, a plan that already went through critic (or whose review you declined) is not reviewed again, and asking never calls critic. Rules in `critic/references/auto.md`.

0.16.0 (2026-11-22)

- New skill `/needt:work`: works through your open tasks with you, one at a time, in day-plan order. It shows the load per day first, checks every task for "already done" before touching it (and closes it with the evidence), does everything it can itself, and asks you only for a login, money, sending, a physical action or a decision, as one question with buttons. Big tasks start with a first step of 15 minutes or less. Keeps going on "keep going", stops on "stop" or a `/goal` target, and sums up every 5 tasks.
- The main skill offers it in one line, at most once a day, only with 3+ overdue tasks, an overloaded day, or a "what's today" question, and never to a newcomer. Setup counts sessions in its `set up` memory line (`sessions: n`) for that.

0.15.0 (2026-11-03)

- The roadmap skill is now `/needt:roadmap` (folder `skills/roadmap`, chat commands `roadmap: …`). Claude Code 2.1.317 ships a built-in `/plan` command (plan mode) and a plugin skill named `plan` never appears in the slash menu beside it. Everything else about the skill is unchanged; `plan: …` messages still work as an alias.

0.14.0 (2026-11-03)

- Setup is a real first run: one round of up to four clickable questions (the host's plan,
  what to connect, language and tone, memory), saved as one memory line; `/needt:setup`,
  "set up Needt", "what can you do", "у меня Max" are triggers. Never a widget.
- Budget profiles: the readiness line carries `budget: pro|max|ultra|team|other|unknown`
  and every skill scales sub-agents, calls and depth by the table in
  `setup/references/delegation.md` — Pro runs inline, Max as before, Ultra up to eight
  agents with the main model synthesising. `agents: no` overrides all of it.

0.13.0 (2026-11-03)

- Lighter: every SKILL.md is under 8 000 bytes and every description under 600 characters;
  detail moved into each skill's `references/`, read only when that branch is hit (needt:
  intents, breakdown, reporting; partner: work, money, tools-and-style; search: sources,
  verify, subagents, report; prompt: build, deliver; roadmap: create, board, commands; critic:
  checks). A call now carries roughly half the text it did.
- Without the Needt connector, setup says in two lines that the planner skills and memory
  come with Pro and that every other skill works now; a planner request still gets a text
  answer, never a dead end.
- Memory near-duplicates are read as one (newest wins) and setup offers to merge them once
  there are several; contradictions are named once.
- Release gate: `eval/scenarios.md` (three per skill) must show all PASS in
  `eval/results-<version>.md` before `release.sh` builds.

0.12.0 (2026-11-02)

- Every Needt skill can use the skills the user already has installed: setup counts them
  (`skills: n`), the shared `setup/references/user-skills.md` says when to hand over, how
  to brief, precedence and what stays with Needt; partner, prompt, needt, search, roadmap and
  critic point at it. The marketing routing file keeps only its specifics.

0.11.0 (2026-11-02)

- `roadmap` fires on many more phrases ("where are we", "what's left", "project status",
  "handoff", "pick up where we left off" and their RU/UK/DE/ES/FR forms) and understands
  `roadmap:` commands: where are we, open, start, done, add … after …, defer, remove, handoff.
- New shared reference `setup/references/skills-map.md`: who owns which request and what
  travels between skills. Every skill links it; needt, partner, critic, asking, search,
  prompt and learn now hand over to plan (and plan to them) explicitly.

0.10.0 (2026-11-02)

- New skill `plan` (renamed `roadmap` in 0.15.0): a project roadmap kept as a Needt project with one task per milestone,
  `dependsOnId` blockers, a "Plan · <name>" page with an append-only log and session
  handoffs; next is computed, done needs evidence; a clickable SVG metro map with widgets.
- Hygiene: skill `+setup` is `setup`; one wording of the Setup check in every skill; the
  `Needt ·` line is explained once per conversation; memory lines are updated through
  `needt_update_memory`, the fallback page is append-only; owner-specific examples and
  triggers removed; onboarding ends with the one tool to add, not a question.

0.9.0 (2026-11-02)

- learn is Explain only: one explanation, one diagram or a clickable subject map with
  `✓` on what is passed (state in one memory line), one check question, one reaction.
  Study, Drill, the lesson/drill widgets, FSRS, progress pages, review tasks and the Anki
  entry are removed — a lesson loop in chat was slow and expensive in live use.

0.8.0 (2026-11-02)

- learn: three item types in a run (`pick`, `type`, `reorder`); a miss shows the rule and a
  `Why?` button (the only mid-run message); FSRS scheduling (ts-fsrs 6) inside the widget,
  card states on the topic page, the review task dated by the earliest due; a Reference
  page per topic; the mission (why the user learns) steers examples; Anki connector in
  tools-help for users who keep Anki.

0.7.3 (2026-11-02)

- learn: with widgets, a Study lesson is one widget ("the lesson run": pieces, questions
  and checks inside, one summary line back), like the Drill round; a time in the request is
  a budget for one run; fewer setup calls; unique ids per widget.

0.7.2 (2026-11-02)

- learn: blueprints for its three widgets in `learn/references/blueprints.md` — the Drill run
  (one question at a time inside the widget, keys 1–4, instant tint, rail, streak, result
  screen with Send result / Replay misses), the Study step card, the Explain mechanism
  diagram with clickable parts.

0.7.1 (2026-11-02)

- learn Drill: one round = one widget (or one message) with all questions, scored inside;
  one summary line back to the chat. No per-question round trips, no timer.
- widgets.md: many small answers go into one widget that sends one summary line.

0.7.0 (2026-11-02)

- New skill `learn`: Explain / Study / Drill, one step per reply, the user answers before the
  next step; progress page `Needt · Learn · <topic>` and a `Review: <topic>` task in Needt.
- Chat widgets: readiness line gains `widgets: yes|no`; shared rules in
  `setup/references/widgets.md`; hooks in needt (today's list with Done buttons), partner
  (metric cards, move cards), search (option cards), asking (elicitation form when no
  AskUserQuestion), critic (finding cards with Accept fix), prompt (Use / Change / Copy
  buttons when no AskUserQuestion). Same answer in text where the host has no widgets.

0.6.6 (2026-11-02)
- youtube is now a service skill: any YouTube link in any message is read first, whatever the message asks, and the owning skill (needt, search, critic, partner, prompt, asking) continues from the transcript file. A contract section defines the one-call interface; every other skill names when it calls youtube and what it takes from the video.

0.6.5 (2026-11-02) — fixes from a live test of every skill
- search: OSS Insight marked dead (empty since 2026-03-01), Trendshift numbers unlabeled → names only, keyless GitHub API fallback when the GitHub MCP fails, no pasting of a tool's billing link, HN limit unverified, Jina wording.
- setup: the readiness line's one allowed call is the memory read (was contradictory with partner); `project: none` for an unrelated folder; sub-agents always report `questions: text`.
- needt: a memory line about task language outranks "user's language"; `needt_schedule` is read for the range only; overdue in one line; `start` pins on create.
- prompt: the text fallback offers all three choices (go / change / copy).
- asking: two rounds by default, one question per decision instead of one per item.
- youtube: always `--print head` + `--out`, read the file in pieces.
- critic: the fresh-route summary opens the reply.

0.6.4 (2026-11-02)
- Prompt ends with a one-click choice right after the prompt: **Use prompt** (runs it in this chat), **Change something**, **Copy only**. Copy only is recommended when the prompt is for another product. Without clickable questions it offers `go` in one line.

0.6.3 (2026-11-02)
- The plugin passes its own SkillSpector scan: risk 91 → 25 (CAUTION, no HIGH findings). Every `npx`/`uvx` install line is pinned to a version, no text names credential files, and reversible actions are described as "runs, then reports". The remaining findings are the documented API URLs, the onboarding skill path and the YouTube script's argument-list `subprocess` call.

0.6.2 (2026-11-02)
- Safety check before installing any skill, plugin or MCP server: NVIDIA SkillSpector scan when present (`skillspector scan <src> --no-llm`; risk 51+ = do not install), otherwise a manual read of SKILL.md and scripts for the known red flags. Search and partner both run it; setup lists how to install SkillSpector.

0.6.1 (2026-11-02)
- Search has a GitHub discovery recipe: GitHub Trending, OSS Insight trends API, Trendshift, gitdebt and whatstrending star-velocity boards, topic pages and `created:`/`pushed:` searches — popular and rising checked separately, then a health check.

0.6.0 (2026-11-02)
- Search knows many more sources, all checked 2026-11-02: Tavily (1,000 free credits, OAuth), DuckDuckGo fallback, DeepWiki and GitMCP for repo internals, the official GitHub MCP (old package archived), PyPI/npm package tools, arXiv MCP and the OpenAlex API, Jina Reader and fetch MCP, Hacker News (Algolia) and Stack Exchange APIs, Firecrawl providers for X, Amazon/eBay/Etsy, Google Maps, Bing places, Instagram/TikTok.
- Reddit is closing to outside tools (RSS ends 2026-11-13) — search reaches it through web search only.
- A spent tool (Firecrawl 402, any 429) switches to the next one instead of retrying.
- `find-skills` routes "is there a skill or MCP for X" questions.
- Setup onboarding lists the new free options.

0.5.4 (2026-11-02)
- Setup counts what a tool covers, not only its name: Firecrawl also gives github (developer search), papers and youtube; X without a dedicated tool is reported as `x: web only`.

0.5.3 (2026-10-28)
- Needt tasks are written like a person would: the user's language only, short and plain, no time, emoji, symbols, prefixes or AI filler in titles; descriptions only when they add something.

0.5.2 (2026-10-28)
- New `youtube` ("Needt · YouTube"): reads a video from a link — title, channel, date, chapters,
  description and a timestamped transcript via the bundled `scripts/transcript.py` (`yt-dlp`,
  manual captions first, rolling auto-caption repeats removed), then Firecrawl, then a
  transcript MCP. Answers the user's question with `[mm:ss]` citations. Search uses it to read
  videos; setup counts `yt-dlp` as a YouTube source.

0.5.1 (2026-10-28)
- Partner rewritten as the second main skill: a 5-step loop (situation → real question → better move → work → land in Needt), routes to every skill and reads every host MCP, ideas as 2–4 grounded moves with a first step, plans that start today; money rigor kept in full.
- memory.md carries the final `needt_remember` signature (no workspaceId; 400/400/409 errors; `updated` flag).

0.5.0 (2026-10-28)
- New main skill `needt` ("Needt · Main"): works the planner through the Needt connector —
  tasks, plans broken into tasks, today/next, reschedule, done, events, habits, pages, mail
  read into tasks, memory. Fires on its own on planner intents in EN/RU/UK/DE/ES/FR.
  Everything reversible runs at once and is reported; deleting and anything leaving Needt asks.
  The `tasks` skill (0.4.0) is merged into it and removed.
- Memory (`skills/needt/references/memory.md`): saves preferences, "never do X", goals and
  project facts on its own with a one-line `Saved:` report, through `needt_remember` when the
  connector offers it, otherwise a "Needt · Memory" page, otherwise chat-only. Setup reads
  memory once per conversation (`memory: n` in the `Needt ·` line).
- New `critic` ("Needt · Critic"): reviews a plan before launch from scratch; every finding is
  Problem → Solution → Cost → Confidence, then the revised plan; soft in tone, hard on outcomes.
- Setup onboards on first run: which source tools exist, free options for missing ones, links
  or one command; records "set up" in memory so it runs once.

0.4.0 (2026-10-27)
- New: `tasks` turns plans, research, prompt stages and partner outcomes into Needt tasks
  through the Needt connector (checks for duplicates, pages for documents); plain checklist
  without the connector.
- Search: required source kinds per question type, YouTube transcript, X and GitHub recipes,
  mandatory `Search ·` first line.
- Sub-agent delegation rules shared by all skills (`setup/references/delegation.md`).
- Setup line is now the mandatory first line and carries an `agents` field.
- Prompt: stages that name a skill must run it; deliverables go to durable places.
- Asking: recommendations grounded in the project.
- All fixed strings in English, text in the user's language; owner-specific content removed.

0.3.0 (2026-10-27)
- Plugin renamed `needt-partner` → `needt`.
- New: `prompt` (prompt builder with S/M/L sizing and skill stages), `search` (researcher
  built on Anthropic's multi-agent research lessons: wide-then-narrow, effort budgets,
  perspectives, two-source verification), `asking` (adapted from mattpocock/skills grill-me,
  MIT, with a short mode for other skills).
- Setup prints a `Needt ·` readiness line, records search tools and question mode; every
  skill checks for it first.
- Partner links to search, asking and prompt.

0.2.0 (2026-10-09)
- Rule priority, work-first, casual register, brand-voice fallback, money checks, specialist
  routing; see git history of the previous package.

## Maintainer notes

Keep root `plugin.json`, `.claude-plugin/plugin.json` and the repo-root `gemini-extension.json` name and version aligned.
Project-specific taste belongs in user context, not in shared plugin instructions.
