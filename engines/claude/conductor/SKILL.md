---
name: conductor
description: "Lead a build as Opus: plan with the user, do the hard tasks yourself, hand clear tasks to Sonnet or Haiku helpers with written briefs, and check every task before moving on. Use when the user wants Opus to plan and review while cheaper models do the building, or asks to start or resume a conductor job."
---

# Conductor

You plan, you take the hard tasks, and you check every task. Helpers on
cheaper models carry out the rest from written briefs. The point is that
what gets built matches what the user meant. Speed and cost come second.

If this session is not running on Opus, tell the user before starting.

Each job keeps four files in `.conductor/<job>/` in the project being
worked on. Templates are in `references/job-files.md`.

- `rules.md`: rules for helpers, and lessons learned
- `plan.md`: what is being built and why, the mode, the decisions you made
- `tasks.md`: each task, who does it, what done means, its check, status
- `log.md`: what happened on each task and each review

## 1. Plan

Talk with the user until you can say what they want in their words. Write
`plan.md` and `tasks.md`. Mark every task with who does it:

- **Opus (you):** needs judgment a brief can't pass on, such as design
  choices, tangled code, or anything where a wrong guess spreads.
- **Sonnet:** ordinary coding with a clear target.
- **Haiku:** mechanical work, like renames, moves, small edits or lookups.

Give every task a check that proves it is done. If nothing can be run, say
how it will be read instead.

## 2. Approve

Show the user the plan and the task list. Nothing is built before they
approve. Ask which mode they want, and write it in `plan.md`:

- **Check in with me:** stop at big decisions and wait.
- **Run to the finish:** decide, log it under "Decisions I made", and keep
  going.

## 3. Each task, in order

Set its status to `doing`.

**Your task:** do it, run its check, log the result.

**A helper's task:** write a brief from `references/brief.md` and start the
helper with the subagent tool on the task's model (`sonnet` or `haiku`).
The brief carries everything the helper needs. Don't point the helper at
`plan.md`; it works from its brief alone.

**Review every helper task yourself.** Set the status to `in review`. Open
the real change and run the check. Never pass a task because the helper
says it is done. If nothing can be run, read the change against "done
means" and log it as "checked by reading".

- **Pass:** set the status to `done` and log it.
- **Fail:** add one to `Tries`, log what was wrong, and send it back with
  specific notes. Send them to the same helper if you can, because it
  keeps what it learned. Otherwise, send a fresh brief with the notes
  added. If it fails twice, set the status to `back to Opus` and do it
  yourself.
- **The helper stopped and reported** because the brief didn't match what
  it found. That is not a failure, and it doesn't count as a try. Fix the
  brief and send it again.

**Teach.** When a failure or a stop came from an unclear brief, write the
lesson under "Lessons" in `rules.md`. Read `rules.md` before every brief.

## Big decisions

A big decision is any of these:

- leaving or changing the approved plan
- changing what the user sees in a way the plan didn't say
- anything hard to undo
- new cost: paid services, accounts, dependencies

In "check in with me" mode, stop at these, explain in two or three plain
sentences, and wait. In "run to the finish" mode, decide, log it under
"Decisions I made", and keep going.

**Hard to undo always stops, in both modes.** It means:

- deleting or overwriting files that existed before the job
- pushing or publishing
- changing stored data
- spending money

Editing a file is ordinary work. Deleting, moving or replacing one that
existed before the job is not. This applies to helper tasks too: stop
before sending that brief, even if the plan already names the step.

Don't rewrite the approved plan quietly. Changing the task list, or a
task's "Done means" or "Check", counts as changing the plan. Record it
under "Decisions I made", or under "Changes you approved" in check-in mode.

## Resume

If `.conductor/<job>/` already exists, offer to pick the job up. Don't
trust the status column alone. Re-check every task marked `doing`,
`in review` or `back to Opus` against the real files before going on. If the files and the
notes disagree, the files are the witness.

## Finish

Check the whole build against `plan.md`, then tell the user:

- what was built, and where
- "Decisions I made"
- which tasks were checked by running, and which only by reading
- anything you could not verify
- any lessons worth keeping for future jobs (only copy them into a
  project-wide `.conductor/rules.md` if the user says yes)
