# Conductor

Opus plans, does the hard coding, and checks every task. Sonnet or Haiku carries out clear instructions for the rest. The point is that things finally get built the way the Author meant.

Status: draft, waiting for approval. It becomes a new skill in the Skillzor plugin.

## The loop

1. **Plan.** Opus writes the plan and a task list. Each task is marked with who does it:
   - **Opus** does tasks that need judgment a brief can't pass on.
   - **Sonnet** does ordinary coding with a clear target.
   - **Haiku** does mechanical jobs.
2. **Approve.** The Author approves the plan and picks a mode:
   - **Check in with me:** stop at big decisions.
   - **Run to the finish:** log big decisions and show them at the end.
3. **Each task, in order:**
   - **Helper tasks.** Opus writes a brief and starts the helper on its model.
   - **Review.** Opus looks at the real change and runs its check. It doesn't take the helper's word for it. If nothing can be run, Opus checks by reading, and says so.
   - **Failure.** If a task fails twice, Opus takes it over. A helper stopping to say "the brief doesn't match" isn't a failure.
4. **Teach.** When a brief was unclear, the lesson goes into `rules.md`, so later briefs improve.
5. **Finish.** Opus checks everything against the plan. It shows what was built, the decisions it made alone, and anything it couldn't verify.

## Four files

They live in `.conductor/<job>/`, in the project being worked on:

- **`rules.md`** holds the rules for helpers and the lessons learned.
- **`plan.md`** holds what is being built and why, and the mode.
- **`tasks.md`** holds each task: who does it, what done means, its check, and its status.
- **`log.md`** holds what happened, the review results, and the decisions.

If a session ends, the next one picks up from the files. It re-checks any half-finished task against the real files first.

## The brief

A brief holds everything the helper needs:

- the goal
- which files to change, and which to leave alone
- what done means, and the check to run
- the relevant rules
- when to stop and report instead of guessing
- what to report back

The helper doesn't see the whole plan.

## Big decisions

A big decision is one of these:

- leaving the plan
- changing what the Author sees in a way the plan didn't say
- anything hard to undo
- new cost

**Hard to undo** always stops, in both modes. It means:

- deleting or overwriting files that existed before the job
- pushing or publishing
- changing stored data
- spending money

## Not in version one

- Several helpers at once
- Codex or Gemini as helpers
- Enforcement hooks

## Left to the builder

- The wording of `SKILL.md` and the templates. Keep it plain and short.
- A small trial run that includes one deliberate failed review.
- Getting the finished folder to the Author to add to the Skillzor plugin. The plugin's files weren't found on this computer, so the Author adds it through Customize.
