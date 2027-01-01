# Needt

**Your Needt planner inside Claude, and seven skills that work without an account:** critique a plan,
find new routes, research with sources, write a prompt, think a decision through, get questioned
about an idea, and work in a code repository.

Try one of these in a new chat:

- "Critique this plan before I launch: …"
- "Is it worth buying 40 vintage jackets at €18 each to resell?"
- "Add a task: call the printer on Friday, 10 minutes." (needs the free Needt connector)

## Skills

| Skill | Command | Purpose |
|---|---|---|
| Needt · Main | `/needt:needt` | Works your planner through the Needt connector: tasks, plans broken into tasks, today/next, reschedule, done, events, habits, pages, mail read into tasks, memory. Fires on its own on planner intents in EN/RU/UK/DE/ES/FR |
| Partner | `/needt:partner` | Main skill #2: a partner in everything — plans, moves, decisions, money. Uses every other skill and every tool the host exposes, does the work instead of advising, lands it in Needt |
| Idea | `/needt:idea` | Invents the route you did not think of: the goal from zero, ways that differ in mechanism, each one attacked before you see the pick; wide mode finds a proven niche, income or profession when there is no idea at all |
| Prompt | `/needt:prompt` | Turns a rough wish into one prompt sized to the task, with ideas and Needt skill stages built in |
| Search | `/needt:search` | Researcher that finds the non-obvious good option for your project — wide then narrow, mixed sources, verified, cited |
| Asking | `/needt:asking` | Finishes your half-written thought, then clickable questions with one unasked-for idea each and the hole it sees in the plan; also for a half-formed idea of yours |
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
own and reports each in one `Saved:` line; its own bookkeeping (how many sessions, whether the work
loop was offered today) is saved without a line. It writes through `needt_remember` when the connector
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
plugins that Partner uses when present.

**Required and optional tools.** The Needt connector is required for the main skill and for
memory; without it they fall back to text in the chat. Everything else — web search, YouTube
transcripts, X, GitHub, Marketing, Small Business — is optional; setup lists what is missing on
first run with free options and a link or one command for each.

## What it runs, sends and fetches

- **One MCP connection, bundled:** `https://mcp.needt.app/mcp`, the Needt planner. You sign in and
  approve it yourself; until then nothing is sent there. Through it the assistant reads and changes
  your own tasks, calendar, pages, habits, reminders and memory lines in Needt. If you allow mail, it
  reads senders, subjects and short previews, never the full text, and sends nothing. As you chat, it saves preferences, decisions and finished
  work there without asking first; say "switch memory off" to stop it.
- **One script, bundled:** `skills/search/scripts/transcript.py` runs the `yt-dlp` program on your
  machine, if you have it, to read a YouTube video you linked. It sends the video address to YouTube
  and nothing else.
- **Pages fetched for research,** only when a request needs them, with the tools your assistant
  already has: GitHub and its API, Hacker News (`hn.algolia.com`), Stack Exchange, OpenAlex, public
  Telegram channels (`t.me`), Jina Reader (`r.jina.ai`), DeepWiki and GitMCP, star trackers
  (Trendshift, gitdebt, whatstrending), the MCP Registry and `skills.sh` when you ask for a skill or
  a connector, and the sites a search finds. The search words or the page address go to that site.
- **Commands it may run on your machine,** where your assistant has a shell and allows it: `yt-dlp`,
  `gh` for GitHub, `npx skills find` when you ask for a skill, and `skillspector` if you have it. In a
  code task, also your project's own tests, builds and git commands. It installs nothing without your
  yes, and commits or pushes only when you or the repository's rules ask for it.
- **Files it may write:** a project roadmap in the open folder (`.needt/plan.json`, or `PLAN.md` without
  the connector) and video transcripts in the system's temporary folder (`needt-youtube/`).
- **Other tools you connected yourself** (Firecrawl, Exa, Tavily, Context7, a browser) are used when
  present. Setup can show the command that adds one; it never runs it for you.
- **Your payments, analytics, mail or CRM tools,** if you connected them, when a business question needs
  their numbers.
- **The daily agent is an offer, not a job the plugin starts.** It gives you a prompt that you schedule
  yourself in your AI.
- **No hooks, no background processes, no telemetry.** The plugin has no server of its own besides Needt.

[Privacy policy](https://use.needt.app/privacy) · [Support](https://use.needt.app/support) · hello@needt.app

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
publication or scheduled sends. Memory lives in your Needt account (or only in the
conversation without the connector); the plugin keeps no other copy of it. No business outcome is guaranteed; final decisions stay with the user.

Changes by version: [CHANGELOG.md](CHANGELOG.md).
