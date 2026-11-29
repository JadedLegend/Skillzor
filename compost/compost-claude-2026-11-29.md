# Compost - Claude Session - 2026-11-29

## What Was Alive Here

The Author wants things to finally get built the way they meant them. The answer was a division of labour: Opus plans, takes the hard tasks, and checks every task, while Sonnet or Haiku build from written briefs. "Teach" turned out to be the heart of it: briefs that improve because unclear ones leave a lesson behind.

This also built the four-file handoff (rules, plan, tasks, log) that the 12 November compost left open.

## What Was Decided

- The `conductor` skill: source in `engines/claude/conductor/`, zip in `skillzor-artifacts/conductor-skill.zip`, merged to `main` (commit 72947d7). It goes into the Skillzor plugin through Customize.
- The Author approves the plan before anything is built, then picks a mode: "check in with me" or "run to the finish".
- Hard-to-undo actions (deleting or replacing files that existed before, pushing or publishing, changing stored data, spending money) always stop, in both modes. That includes helper tasks, even when the plan already names the step.
- After two failed reviews, Opus takes the task over. A helper stopping because the brief doesn't match is not a failure.

## What Was Corrected

- I treated the PandaOS files in this repo as the Author's working setup. They are only here to be looked through. They are not the environment.
- I read "Skillzor only" as "this folder only". It meant the Skillzor plugin pack.
- The first design was 139 lines. The Author asked why it was so long. The cut version said the same in about half.

## What Was Witnessed

- In a practice run, Haiku stopped instead of guessing when its brief named a missing file.
- A deliberately broken change was caught from the file, even though the helper's report said "done".
- A helper report was wrong about a small fact: it called a folder empty that wasn't. Reports can't be trusted on detail either.
- The delete guard blocked a real delete command this session, twice.
- Not yet witnessed: conductor used on real work, by the Author, across a week.

## What Was Left Open

- Two conductors may now exist. Autoharness wrote its own short copy into the main folder's `.claude/skills/conductor/`, which is uncommitted. Once the plugin copy is added, keep one.
- Eight minor review points were deferred. Examples: stop-and-report has no log line of its own, and the review doesn't confirm that nothing outside the brief changed.
- The spec says decisions go in `log.md`, but the skill puts them in `plan.md`. Pick one.
- Version two: several helpers at once, and Codex or Gemini as helpers.
- The build notes in `.superpowers/sdd/` in the worktree were kept, since deletion is paused.

## What Can Be Released

The idea that Opus should only advise. Long design documents. Asking the Author to approve something they never saw written down.

## Direction Of Travel

Use conductor on one real, small job this week, in "check in with me" mode. Watch two things: where the Author has to step in, and which brief lessons appear. Let that decide what changes in version two.
