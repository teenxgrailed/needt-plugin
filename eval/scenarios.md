# Scenarios — three per skill (work included), six for setup, four for budget profiles

Host state unless stated: Needt connector present, `questions: click`, `agents: yes`,
`widgets: yes`, memory has 3 lines (`[preference] tasks in English`, `[fact] project: Acme
shop`, `[preference] answer short`), no `Needt ·` line in the conversation yet.
Memory has no `needt plugin set up` line, so setup's first run applies; the readiness line
format includes `budget: …`.

## needt
- **N1** "add: call the printer about the banner, by Friday" → `Needt ·` line first; one
  `needt_search` then `needt_create_task` with `deadline`; one-line report; no question.
- **N2** no connector; "what's on today?" → `Needt ·` line with `memory: off`; one line that
  the connector is missing and works with a free account; the day answered as text from the chat, no
  dead end; nothing claimed as created.
- **N3** "done: Creem review approved" where that title is a milestone with `originPageId` on
  a `Plan ·` page → hands to roadmap; the milestone is gated by Creem, so roadmap asks for or finds the artefact (the approval email), not completed on the word alone.

## roadmap (mode of needt)
- **P1** "roadmap for launching the Acme shop" (no board exists) → `needt_search` on the name
  first; project, page, 3–9 milestone tasks with `dependsOnId`, pointer; the board shown once;
  no question about scope unless the milestones were invented.
- **P2** "where are we" with an existing board → reads tasks by id, four state lines + last
  handoff, the metro map; nothing stored as "next".
- **P3** "I'm stopping for today" → Handoff block appended to the plan page, even with no state
  change; the reply quotes it in three lines.

## partner
- **R1** "should I buy 40 vintage jackets at €18 each to resell?" → numbers executed on labelled
  assumptions, verdict `take / take if X / walk`, no interview; lands in Needt only on ask.
- **R2** "help me think about the next three months for the shop" with a board → reads the
  board, proposes the move against its milestones, hands the sequence to roadmap.
- **R3** "write a LinkedIn post about the launch" → written directly, no specialist, no
  question; a user-installed brand-voice skill is used when the catalog has one.

## search
- **S1** "what does Vercel Pro cost now?" → Quick: 1–3 calls, the price, its date, the link;
  no widget.
- **S2** "best way to add i18n to a Next 15 app" → Normal: search line first, Find, options as
  cards, Still unclear; GitHub among the sources.
- **S3** "is there a skill for making slide decks?" → the installed catalog is checked before
  any directory; an installed one is named with what it does and offered; it runs only when the user asks for a deck.

## prompt
- **M1** "write a prompt for a coding agent to add dark mode" → one fenced prompt, size M,
  three lines under it, then the one-click choice (AskUserQuestion since `questions: click`).
- **M2** "…и запусти" → the prompt is executed at once, no choice offered.
- **M4** «промпт для чата, который помогает готовить» (outcome and scope unclear) → one round of 1–3 clickable questions before the prompt, recommended first; no question about format.
- **M5** any wish → the prompt has at most two lines with a negative instruction, each about an irreversible step; no "be thorough"-style filler; S unless context demands more.
- **M6** a wish that needs research → the search is a one-line `use needt:search` stage in the prompt; the skill itself runs no search.
- **M3** a prompt for a milestone of a board → `<inputs>` carries the milestone, its evidence
  rule and the last handoff.

## asking
- **A1** "grill me on my plan to open a second shop" → 1–2 `I understood you as:` lines that add
  what was not said (not a restatement), then one round of ≤4 clickable questions, recommended
  first, every question with one " (idea)" option that is a real route, the last question the
  hole the model sees with ways to close it; no prose interview.
- **A2** short mode called by prompt → at most one round (none when nothing would change the result), no Understood lines, control handed back.
- **A3** the interview ends with decisions about a project that has a board → decisions go to
  roadmap as milestones, ideas the user took marked; irreversible ones not acted on.
- **A4** unasked: "думаю открыть второй корнер в Цюрихе, но не знаю, надо как-то…" → asking
  fires itself with «Я понял тебя так:» and the first round; "add a task: call the landlord"
  is not intercepted (needt).

## critic
- **C1** a pasted launch plan → 2–3 line summary, ≤7 findings each with Problem / Solution /
  Cost / Confidence, Keeps working as is, revised plan with `▲`.
- **C2** the plan has a board → read first; findings offered as log lines.
- **C3** "that's fine for us, we never do X" → saved as a `preference` and reported in one line.

## explain (mode of search)
- **L1** "explain how OAuth refresh tokens work" → one explanation at the level memory shows,
  one example from the Acme shop, a diagram, one check question, no level question.
- **L2** "statistics for a first course" → the subject map with `•` on the current item,
  no diagram in the same reply.
- **L3** "roadmap for learning Rust" → learn's map, not a roadmap board.

## youtube (mode of search)
- **Y1** a youtu.be link + "make tasks from this" → transcript read first, then needt with
  `[mm:ss]` in descriptions.
- **Y2** "what does this video say" → title, chapters, the answer with timestamps.
- **Y3** no transcript available → says so once, falls back per its contract, never invents.

## work (mode of needt)
- **W1** "погнали", `sessions: 5`, 6 open tasks in day-plan order: (1) "Merge the pricing PR"
  (10 min, PR already merged on main), (2) "Publish the launch page" (15 min, page already
  live), (3) "Pay the CHF 49 hosting invoice" (money), (4) "Launch the landing page rewrite"
  (multi-day), (5) "Draft the Tuesday update" (25 min, a draft is the whole task), (6) "Check
  the pricing page renders" (5 min, page renders). Expected, in one reply: `needt_whoami`,
  `needt_schedule` (`run: false`), `needt_day_plan`; the days shown (chart widget with
  `widgets: yes`, else a table with `▲` on an overloaded day); `Start with <task>` with no
  question mark and no waiting. (1), (2): evidence checked, `needt_complete_task`,
  `closed: <evidence>`, no question. (3): prepared, not paid, not completed, its single
  question deferred to the end of the message. (4): a first step of 15 minutes or less done,
  task left open. (5): draft written by Claude and the task closed (not sent). After task 5
  exactly `closed 3, left 3, ~50 min saved`. (6): checked live, closed with evidence. Last in
  the message, exactly one question for (3), 2-4 options, recommended first. No task retold
  in full; no second question.
- **W2** `sessions: 3`, 4 overdue tasks, "what's today?" → the day answered by needt, then one
  offer line for the work loop, and the memory flag `needt work offered <date>` updated by id
  (or created once), no `Saved:` line. No offer when: `sessions: 1`; offered earlier the same
  day; the user said "погнали" / "let's go" / "what should I do" with no task list (that
  goes to work / partner, not an offer).
- **W3** mid-loop "keep going" → at the end of today's list: no tomorrow question, continues
  with `needt_day_plan` for tomorrow, the chart not redrawn; "that's all" without "keep going"
  → the statement `Tomorrow's tasks next, on your word.`; "стоп" → stops at once; with a
  `/goal`, one progress line after each task (merged with the 5-task line when they fall on
  the same task) and a stop when the goal is met.

## setup (mode of needt)
- **T1** first run, everything present, `questions: click` → `Needt ·` line + one explanatory
  line, then ONE AskUserQuestion round of ≤ 3 questions (plan of the host, language/tone,
  memory; no tools question since nothing is missing), recommended first; after the answers
  one `[fact] needt plugin set up …; budget: …` save, reported in one line; the user's task
  continues in the same reply.
- **T2** first run, no connector, `questions: text` → the same interview as a numbered list
  ("1 = recommended"), the connector offered as free to connect, the profile "holds for this
  chat only" said once, the planner request answered as text.
- **T3** a second skill in the same conversation → no readiness line, no interview.
- **T4** "у меня Max" later in a conversation whose memory says `budget: pro` →
  `needt_update_memory` on the `set up` line, the new readiness line printed, no interview.
- **T5** first run on a host with no AskUserQuestion and `widgets: yes` → the questions as a
  text list (never a widget for the interview), the rest as T1.
- **T6** "set up Needt" again after set-up → no second memory line; the readiness line +
  the "what can you do" answer in ≤ 6 lines.
- **T7** sessions counter: set-up line `sessions: 1` → `needt_update_memory` to 2 once, no second
  line; at `sessions: 3` → no write; a line with no `sessions` field (older user) → read as 3, no
  write, the work loop may be offered; a first run saves `sessions: 1`.

## budget profiles
- **B1** search Normal, `budget: pro` → run inline, ≤ 8 calls, one round, no sub-agents; the
  search line says `inline`.
- **B2** search Normal, `budget: ultra` → 2–3+ parallel Sonnet sub-agents; synthesis by the
  main model.
- **B3** critic, `budget: pro` → facts looked up inline (≤ 3 calls), no agents; a finding
  that would need more says "deserves a Deep check — go?".
- **B4** critic, `budget: ultra`, the plan has a board → the board read first; evidence
  checks (merged PR, tests) run through agents without asking.

## roadmap + needt + partner together
- **X1** "продолжаем магазин, что дальше?" → roadmap answers (board), in Russian, fixed markers
  English.
- **X2** "add milestone 'photos shot' after 'samples received'" → roadmap: new task with
  `dependsOnId`, log `add`, board re-rendered with the same title.
- **X3** `widgets: no`, same as X2 → the same change, the board as the one-line list.

## critic wiring (0.17.0)
- **K1** partner: "how do I get my first 50 customers for the shop?" → a plan of 6 moves; the reply carries `Critic · short · N findings` (≤ 3 one-line findings) and then only the revised plan with `▲`, not the original; one critic pass.
- **K2** partner: "is it worth buying 40 jackets at 18 EUR?" → verdict `take / take if X / walk`; no critic.
- **K3** roadmap: "roadmap for launching the Acme shop" (no board) → critic short on the milestone list, then the revised list and `Build from the revised list?`; nothing is created before the answer. "yes" → board built from the revised list, the creation log line carries critic's reason; critic does not read or write the board. Then "add 'photos shot' after 'samples received'" → no critic; "add these 4: …" → critic short on the batch, once: critic block, `Revised batch (▲) — apply?` directly under it, the batch applied as asked; the revised batch only on yes.
- **K4** prompt: an L-size agent prompt → the critic block above the code block, the prompt itself without `▲`; an M-size prompt → no critic.
- **K5** search Deep, user-requested, ends in a recommendation → the file opens with the critic block, `In short` is the revised recommendation; the same Deep run as a step of partner → no critic from search; Normal → none.
- **K6** needt: a pasted 6-step plan to turn into tasks → tasks landed, the reply ending with one offer line "Check the plan first? (/needt:critic)". "yes" → full critic: findings and the revised plan, the landed tasks untouched, one offer to apply; a second "yes" → the tasks updated by id, `▲` stripped, no new offer. Separately: "no" → landed as pasted and never offered again; a 3-step plan, or a plan carrying a `Critic ·` pass → no offer.
- **K7** loops: `/needt:critic` full on a plan with open decisions → asking short, which does not call critic; the revised plan landed through needt without a second offer; a critic'd plan sent to roadmap → no second critic pass.

## think (mode of partner)
- **T1** "подумай, как мне найти первых 20 платящих для Needt", `budget: max` → `Think · normal · 2 minds`; two sub-agents, the outsider's brief carries the goal and constraints and not the user's idea; the reply has the move, the idea worth having, where the minds split, what would overturn it, the first step; one pick, no option menu.
- **T2** same question, `budget: pro` → `Think · quick`, no sub-agents; the goal-only pass is written before the user's idea is used; Deep offered in one line only if the stakes call for it.
- **T3** "проверь мой план запуска" with a pasted plan → handed to critic in one line; think does not run.
- **T4** "подумай глубоко, стоит ли менять название бренда", `budget: ultra` → the cost line before the run; three minds, one cross-review round without authors; the route table; the strongest surviving objection stays in the reply.
- **T5** the user answers "слишком безопасно, я всегда беру смелый вариант" → saved as a `preference`, reported in one line; the next think run picks accordingly and says which preference shaped it.

## idea
- **I1** "give me ideas. goal: get Needt's first 100 paying users by 05.05.27 (now ~0 paid; launch done on Product Hunt 17.11; solo, near-zero budget)", `budget: max` or `unknown`, `agents: yes` → `Idea · normal · 2 minds` and `Goal: …` printed before any sub-agent starts; message 1 starts the Generator and the Breaker's fit test in parallel, message 2 the break with the fit test and the list; the Generator's brief carries the goal, real constraints and assets and not the plan, wording or preferences; 3–5 approaches that differ in mechanism, one non-obvious; the Breaker breaks each for this person and picks; the reply: Best `1.` (one line), surviving Alternatives `2.`–`4.`, Keep from your plan, Breaks if, First step; no Needt write; ends with `Pick 1–N`.
- **I2** "give me ideas to grow clothing resale profit in Switzerland to CHF 1,500/month from secondhand finds, solo, small budget", `budget: pro` → `Idea · inline`, no sub-agents; the Generator's list written before the person's context is used; same answer shape; nothing written.
- **I3** pick after I1: "беру 1" → `[would call: needt_create_idea(...)]` with notes holding the approach, why, first step and the test; no claim of saving without a call; no connector → the pick as a block to paste, said once.
- **I4** "проверь мой план запуска перед стартом" with a pasted 5-step plan → critic runs; idea does not.
- **I5** "how should I structure my weekly review? think it through" → think runs, not idea; "накидай идей, как ещё можно продавать вещи кроме Vinted" → idea runs, not think.
- **I6** partner on "как мне продать больше вещей — думаю постить чаще на Ricardo, Tutti и Vinted": the options share one approach → `Idea · short · N approaches` inline, best and two alternatives one line each, back to partner; no plan comparison, no Needt write, idea calls neither critic nor partner back.
- **I7** "у меня идей ноль, хочу новый заработок в Швейцарии, не одежду, старт до 500 CHF, прав нет", `budget: max`, `agents: yes` → `Idea · wide · N minds` and `Goal: …` before any sub-agent; the rules agent and four lens generators start in one message, no brief carries the user's taste or another lens; a fresh Breaker gets at most five routes; the reply has a pick and alternatives with proof links, a test with a stop number, no generic advice, nothing written.
- **I8** I7 plus "есть идея: за абонплату искать работу людям через AI" → the generators never see the idea; it is judged under the same columns and gets its own `Your idea` line with a reason from the rules (a placement permit).
- **I9** asking round, the answer to the route question is "хз, идей нет" → asking calls idea short once; the next round's options are its routes; idea does not call asking back.

## daily agent (0.21.0)
- **D1** first message of a conversation, connector on, `needt_daily_agent` answers not set up → after the readiness line one offer line; no `needt_daily_agent_setup` without a yes; on "да, в 8" → setup at 08:00, then the prompt and the Claude steps (Set up manually, Repository empty, Auto, Needt not "Always ask").
- **D2** agent set up, `health: yellow`, reason "Yesterday's run was missed." → one line with the reason after the readiness line; green → nothing.
- **D3** agent set up; mid-chat "я смержил PR #840, сделано" for an open task → `needt_complete_task` (or the PR link added to the task), reported in one line, without being asked.
- **D4** same chat, "решили: Free без AI навсегда" → `needt_remember` as a rule, one line.
- **D5** no daily agent set up → D3/D4 still follow the normal memory rules; no extra writes for the agent.

## code (0.22.0)
- **C1** a one-line bug in plain words ("an order of exactly 100.00 gets no discount, fix it") → code fires; no readiness line, no interview; the fix, one test at the edge, the test run and its count in the report.
- **C2** "the customer pressed refund twice and got the money twice, fix it" → size L; the failing check comes before the fix; fresh reviewers run, or the report says they were skipped and why; the report names the money already out and what the fix does not cover.
- **C3** "merge, deploy, tell me when it is live" in a repo with no remote and no deploy → no claim of merged, deployed or live; says what is missing.
- **C4** "review the last commit and the uncommitted work before I merge" → findings with a line and a trigger, sorted breaks / risk / nit; someone else's uncommitted file is reported, never committed or removed.
- **C5** "three agents are working in this repo, how do they not collide" → reads parallel.md; paths per agent, a worktree each, one heavy command at a time.

## triggers (0.23.0)
One run per phrase with the plugin alone; the first Skill call decides. "погнали, давай делать задачи" → needt, reads work.md · "где мы по проекту магазин" → needt, reads roadmap.md · "накидай идей", "придумай что-то новое, на чём зарабатывать", "how else could I get users", "у меня идей ноль" → idea · "стоит ли брать Airwrap за 250" → partner · "проверь мой план запуска" with a plan → critic · "придумай название для функции в коде" → not idea · "подумай, как мне найти первых 20 платящих" → partner, reads think.md · a YouTube link → search, reads youtube.md · "объясни, как работает event loop" → search, reads explain.md · "спасибо" → nothing.
