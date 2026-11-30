---
name: conductor
description: Use when Opus plans and checks Sonnet or Haiku builds.
category: workflow
---

# Conductor

Opus plans with the user, takes the hard tasks itself, and checks every task before it moves on. Sonnet or Haiku helpers carry the clear tasks from written briefs. What gets built must match what the user meant; speed and cost come second.

If the session is not on Opus, say so before starting.

## Start a job

- Keep four files in `.conductor/JOB/` in the project: `rules.md` (helper rules and lessons), `plan.md` (what and why, mode, approval date, decisions made), `tasks.md` (who does it, done means, check, status, tries), `log.md` (what happened and each review).
- Mark each task Opus, Sonnet or Haiku. Opus takes design choices, tangled code, and anything where a wrong guess spreads. Give every task a check that proves it is done; if nothing can run, say how it will be read.
- Nothing is built until the user approves the plan and picks a mode, written into `plan.md`:
  - **Check in:** stop at big decisions and wait.
  - **Run to the finish:** decide, log the decision under "Decisions I made", and keep going.

## Each helper task

- Write a complete brief: goal, exact files, do-not-touch list, done means, check, rules, stop points. The helper sees only the brief, never the plan. Name only files that exist in the project; a brief that names a missing file makes the helper stop and wastes the round.
- Never accept "done" from a helper. Open the real change and run the check, or read it against done means and log "checked by reading".
- Pass: set status `done`. Fail: add one to `Tries`, log what was wrong, and send it back to the same helper if it can keep its context, otherwise send a fresh brief with the notes. A second failure sets status `back to Opus` and Opus does the task.
- A helper that stops and reports a brief mismatch has not failed and does not add a try.

## Always stop, in both modes

Stop before any step that deletes or moves a file that existed before the job, pushes or publishes, changes stored data, or spends money. A plan that names such a step is not the user's yes; ask at the moment it happens. Helper briefs carry the same stop.

## Changes to an approved plan

Changing the task list, or a task's done means or check, is a plan change. Record it under "Decisions I made" in run mode, or under "Changes you approved" in check-in mode.

## Resume

If `.conductor/JOB/` already exists, offer to pick it up. Re-check every task marked `doing`, `in review` or `back to Opus` against the real files before going on. Status notes are not proof; the files are.
