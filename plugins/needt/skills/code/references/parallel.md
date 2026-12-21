# Parallel — several agents on one repo or one machine (mode of code)

Speed comes from work that is truly independent. Everything else is faster in one agent. How many
agents may run is the budget profile's call ([delegation](../../needt/references/delegation.md)).

## Split

- List the parts and what each waits for. Start only parts that wait for nothing.
- **One writer per file.** Every brief names the paths its agent may change. Two parts that need the
  same file go one after the other, or the shared piece lands first.
- Each writer gets its own worktree and branch. Shared by all worktrees, and easy to forget: the
  database, ports, caches, linked `node_modules`, generated files.

## Brief

The goal, the paths it owns, the check that must pass, what is already decided or ruled out, and
what needs the user's yes. Point to files; do not retell them. No conclusion you want confirmed.

## Shared machine

- One heavy command at a time for everyone: `flock /tmp/heavy.lock <command>`. No `flock` (macOS)
  → one agent owns builds. Cap test workers (`--maxWorkers=2`). Leave full runs to CI.
- Look at the load and free memory before a build. Already swapping → wait, or use CI.
- Note the process id of every server you start and stop it when its job is over. Never stop a
  process you did not start without asking.
- A command longer than a few minutes runs detached, with a log named after the branch and commit.
  A log for another commit proves nothing about this one.

## Collect

1. Before an agent commits: `git diff --name-only` stays inside its paths.
2. For every report, open one thing yourself: the diff, the test result, the live version. "Done"
   from an agent is a claim.
3. Merge one branch at a time and run the checks on the merged result; two green branches can be
   red together.
4. Remove a worktree only when its work is merged or pushed and `git status` there is clean.

## Handing over to another session

Up to 15 lines: the goal, what is decided, **what was tried and dropped, and why**, the state
(branch, commit, what is running), the exact next step, what waits on the user. The dropped list
is what saves the next session from repeating it. It goes to the project's board when it has one
([roadmap](../../needt/references/roadmap.md)), else to a page or the chat.
