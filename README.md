<div align="center">

<img src="assets/icon.svg" width="112" height="112" alt="Needt Plugin icon">

# Needt Plugin

**Eight skills for Claude, Claude Code and Codex. Seven work without an account.**

Paste a plan and get it back with the holes fixed. Ask for ideas, research, a better prompt or a code review.
The eighth, `/needt`, connects your AI to the [Needt](https://needt.app) planner: tasks, calendar, habits and pages.

[![Version](https://img.shields.io/badge/version-0.23.1-6E6AE8)](https://github.com/teenxgrailed/needt-plugin/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)
[![MCP](https://img.shields.io/badge/MCP-mcp.needt.app-6E6AE8)](https://needt.app/resources/mcp/)
[![Works with](https://img.shields.io/badge/works%20with-Claude%20·%20Claude%20Code%20·%20Codex-black)](#install)
[![MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.teenxgrailed%2Fneedt-black)](https://registry.modelcontextprotocol.io/v0/servers?search=needt)
[![Featured on Plug and Ship](https://plugandship.dev/badge/needt.svg)](https://plugandship.dev/p/needt)

[Try it](#try-it) · [Install](#install) · [Skills](#the-skills) · [How it works](#how-it-works) · [Privacy](#privacy) · [needt.app](https://needt.app/plugin/)

</div>

---

## Try it

```sh
claude plugin marketplace add teenxgrailed/needt-plugin && claude plugin install needt@needt
```

Start a new Claude Code chat and paste a plan you are about to act on:

> Critique this plan before I launch: I sell a $29 Notion template for freelance designers. Plan: 1) post it on Product Hunt on Saturday, 2) email my 140 subscribers the same morning with a 50% launch discount, 3) if I get 20 sales, build a second template the week after. Keep the reply short.

Part of the reply (a real run on 31 December 2026 with Claude Sonnet, no Needt account; the business is invented):

> **1. Holiday launch**
> - **Problem:** this Saturday is January 2, so your one launch email lands on a holiday weekend.
> - **Solution:** send it Tuesday, January 12.
> - **Cost:** 10 days' wait.
> - **Confidence:** medium (judgment about inbox attention).
>
> **2. 20 sales is a very high bar**
> - **Problem:** it means 14% of your list buying if Product Hunt adds nothing. At 2–5% you'd get 3–7 sales.
> - **Solution:** continue at 7 or more sales in 7 days. Below that, talk to 5 designers before building anything.
> - **Cost:** a few hours if you miss.
> - **Confidence:** guess (the conversion range is a rule of thumb).

It found two more problems and ended with the whole plan rewritten. The first reply in a chat also starts with a one-line check of the tools it can use.

## Install

**Claude Code** — the line above, or inside Claude Code: `/plugin install needt --marketplace teenxgrailed/needt-plugin`. Update later with `claude plugin update needt@needt`.

**Claude** (web, Desktop) — [download `needt.plugin`](https://github.com/teenxgrailed/needt-plugin/releases/latest/download/needt.plugin), then **Customize → Plugins → Add → Upload plugin**.

| Where | How |
|---|---|
| **Codex** | `codex plugin marketplace add teenxgrailed/needt-plugin` |
| **Single skills** (Claude, Cursor, any agent that reads `SKILL.md`) | `npx skills add teenxgrailed/needt-plugin` and pick the ones you want, or download a skill zip from the [latest release](https://github.com/teenxgrailed/needt-plugin/releases/latest) → **Customize → Skills → Upload** |
| **Gemini CLI** | `gemini extensions install https://github.com/teenxgrailed/needt-plugin`, then `/mcp auth needt` inside Gemini CLI |
| **Any MCP client** | Remote server `https://mcp.needt.app/mcp` (streamable HTTP, OAuth) |

Then start a new chat and just talk — *"what's on today?"*, *"help me think about pricing"*, *"find the best way to…"*, *"roadmap for my app"*. You never have to name a skill.

## The skills

| Skill | What it does | |
|---|---|---|
| **`/needt`** | Your planner in every chat. Adds, moves and finishes tasks, breaks plans into steps, reads your day across calendars, logs habits, writes pages, turns mail into tasks, remembers how you work. Starts on its own when you say *"add…"*, *"remind me…"*, *"what's today"*, *"move…"*, *"done"* — in English, Russian, Ukrainian, German, Spanish and French. | Free, needs an account |
| **`/needt:partner`** | Business partner. Reads your real numbers from whatever your AI is connected to, finds the real question, picks the best of two or three moves, does the work and lands it in Needt. Calls the other skills itself. Money ends in a verdict: *take*, *take if X*, *walk*. | Free |
| **`/needt:idea`** | The route you did not think of. Starts from the goal, not from your plan: one agent proposes different ways to get there, another attacks each of them, and you get the pick with the cheapest test that could prove it wrong. No idea at all, or a new income or niche to find? Wide mode sends out four lenses and keeps only what someone already pays for. | Free |
| **`/needt:search`** | Research that finds the good option, not the first one. Web, YouTube transcripts, X and GitHub, wide first then deep. Opens with the **Find** — the non-obvious thing — and dates every source. | Free |
| **`/needt:prompt`** | A rough wish becomes one prompt of the right size, with stages that use the other skills — then one click: **Use prompt**, **Change something** or **Copy only**. | Free |
| **`/needt:asking`** | Grill-me: clickable questions in rounds until nothing is assumed. A short mode the other skills use to clarify. | Free |
| **`/needt:critic`** | Takes a plan apart before launch, gently: every finding is **problem → solution → cost → confidence**, then the fixed plan in full. | Free |
| **`/needt:code`** | Work in your repo, from request to proven result. Sizes the ceremony to the risk, sees a bug fail before fixing it, reviews with fresh eyes, says *live* only when the live version matches, and stops parallel agents from editing the same files or using up your machine's memory. | Free |

Inside those eight, the rarer jobs are modes you reach by just asking:

| Say | Mode of |
|---|---|
| *"let's work"* — your open tasks, one at a time, closed on evidence | `/needt` |
| *"roadmap for…"*, *"where are we"*, *"handoff"* — a project board that survives sessions | `/needt` |
| *"set up Needt"* — first-run interview and the `Needt ·` readiness line | `/needt` |
| *"think it through"* — two independent minds, one answer | `/needt:partner` |
| any YouTube link — read first, with timestamps | `/needt:search` |
| *"explain…"* — the mechanism, an example from your world, one check question | `/needt:search` |

`/needt` and its modes connect to your planner over MCP, so they need a Needt account. Every plan works, Free included: connect, read and write. [Free](https://needt.app/pricing/) has 15 auto-scheduled tasks a month, 1 calendar account and 3 active habits. The other seven skills work without an account.

<p align="center">
  <img src="assets/screens/app-home.webp" width="19%" alt="Needt home">
  <img src="assets/screens/app-tasks.webp" width="19%" alt="Needt tasks">
  <img src="assets/screens/app-calendar.webp" width="19%" alt="Needt calendar">
  <img src="assets/screens/app-habits.webp" width="19%" alt="Needt habits">
  <img src="assets/screens/app-mail.webp" width="19%" alt="Needt mail">
</p>
<p align="center"><sub>Real Needt screens. <code>/needt</code> calls Needt's own tools over MCP — the same ones the app uses.</sub></p>

## How it works

**Widgets.** In Claude Desktop, where the chat can render widgets, the skills show what has a
shape as one — today's list with Done buttons, option cards, money metrics, finding cards with
*Accept fix*, a subject map, a project roadmap as a metro map. Everywhere else the same answer arrives as
text. Rules: `plugins/needt/skills/needt/references/widgets.md`.

**A first run that asks.** The first time a skill fires, setup asks up to four clickable questions — which plan this AI app is on, what to connect, language and tone, memory — and saves the answers as one memory line. Say *"у меня Max"* or *"switch memory off"* later and it updates. *"Set up Needt"* runs it on demand.

**Fits your plan.** The readiness line carries `budget: pro | max | ultra | …`, and every skill scales to it: on Pro, research runs inline and no sub-agents start unless you ask; on Max, independent sweeps run in parallel on Sonnet; on Ultra, up to eight agents with the main model synthesising. Table: `plugins/needt/skills/needt/references/delegation.md`.

**One readiness line.** The first skill you use in a chat prints a line like
`Needt · ready · project: Acme · tone: casual · search: web, youtube, github · questions: click · agents: yes · memory: 12`.
Every other skill reads it instead of checking again; the first time it appears it says in one line what it is.

**Memory that follows you.** When you say *"remember…"*, *"never do X again"*, or correct how something was done, the plugin saves one line to your Needt memory (`Saved: …`) and every skill treats it as a standing instruction — in any chat, on any device. Secrets, health details and one-off facts are never saved. Turn it off any time in the Needt app.

**The skills call each other.** One skill owns each kind of request and the others hand over in the same reply: a YouTube link or an unsure fact → search, a missing answer → asking, tasks and roadmaps → needt, a repo → code. The map of owners and hand-offs: `plugins/needt/skills/needt/references/skills-map.md`.

**Uses your own skills too.** The readiness line counts the other skills in your catalog (`skills: n`), and every Needt skill hands the part they own to them — a deck to your pptx skill, a deploy to your runbook, a campaign to your marketing skill — briefed from what is already known and delivered in the Needt skill's voice. Rules: `plugins/needt/skills/needt/references/user-skills.md`.

**Uses what your AI already has.** Skills route to the tools your host exposes — web search, Firecrawl, Exa, GitHub, Context7, YouTube — and say so when something is missing instead of faking it. On first run, setup lists free ways to add the missing ones in a few lines.

**Parallel and cheap.** Independent research runs in parallel sub-agents on a faster model; synthesis, judgement and verdicts stay with the main model.

**Checks what it installs — and itself.** Every release passes a 30-scenario eval (`eval/`), its own SkillSpector scan (risk 25/100, no high findings) and size caps (each skill under 8 KB, each description under 600 characters). Before recommending a new skill, plugin or MCP server, the plugin scans it with [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) when it is installed (risk 51+ means it is not installed), or reads its files for known red flags.

**Asks only when it matters.** Reversible actions run and get reported in one line. Sending, posting, paying and deleting always wait for your yes.

## What's in this repo

```
plugins/needt/                 the plugin (skills, manifests, MCP connection)
eval/                          release gate: scenarios and results per version
release.sh, build-standalone.py  gate + build
  skills/<name>/SKILL.md       one folder per skill
  .mcp.json                    https://mcp.needt.app/mcp
.claude-plugin/marketplace.json   Claude Code marketplace
.agents/plugins/marketplace.json  Codex marketplace
server.json                    MCP Registry entry
gemini-extension.json, GEMINI.md  Gemini CLI extension
glama.json                     Glama listing
assets/                        icon and screenshots
```

## Privacy

The plugin is Markdown instructions, one small Python script for YouTube transcripts (runs only if `yt-dlp` is installed), and one MCP connection to `https://mcp.needt.app/mcp`. No hooks, no telemetry. Your assistant reads and writes your own Needt data through that server after you sign in with OAuth. When you ask for research, it also opens public sites such as YouTube and GitHub: [the full list](plugins/needt/README.md#what-it-runs-sends-and-fetches).

[Privacy policy](https://use.needt.app/privacy) · [Terms](https://use.needt.app/terms)

## Support and contributing

Questions and bugs: [open an issue](https://github.com/teenxgrailed/needt-plugin/issues) or write to hello@needt.app.
Ideas for a skill, a better trigger phrase in your language, a sharper rule — pull requests are welcome. Run `claude plugin validate plugins/needt` before sending one.

Changelog: [plugins/needt/CHANGELOG.md](plugins/needt/CHANGELOG.md).

<div align="center"><sub>Made by <a href="https://needt.app">Needt</a> · MIT License</sub></div>
