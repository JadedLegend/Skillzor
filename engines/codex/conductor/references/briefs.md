# Brief templates

Copy one, fill every section, and send it as the helper's whole message. If a
section has nothing in it, write "none".

---

## Perception brief (Sol)

You are a different perception, not an approver. Read only. Change nothing,
and start no helpers.

- **The user's words:** <exact words, not your summary>
- **The plan and tasks:** <paste them>
- **Files worth reading:** <paths>

Answer plainly:

1. What do you see here that the plan doesn't?
2. Where has the plan replaced the user's words with something more familiar?
3. What one piece does everything else depend on?
4. What would you do differently, and what would that cost?
5. What don't you understand?

If you see nothing to add, say so. Don't invent an objection.

---

## Coder brief (Luna)

Follow this brief exactly. If anything is unclear, stop and report instead of
guessing. Start no helpers.

- **Goal:** <one or two sentences, and how it fits the larger build>
- **Files to change:** <exact paths, and what changes in each>
- **Do not touch:** <paths. Anything not listed above also counts>
- **Done means:** <what is true when finished, stated so it can be checked>
- **Check to run:** <exact command, and what passing looks like>
- **Rules:** <the lines from `rules.md` that apply, including lessons>
- **Stop and report if:** what you find doesn't match this brief, the task is
  bigger than described, or it would delete, move or replace a file that
  already existed, push or publish, change stored data, or spend money.
  Stopping is the right move, not a failure. <task-specific stops>
- **Report back:** what changed (paths), the check's pasted result, and
  anything that didn't fit.

---

## Reviewer brief (Terra, and separately Sol)

Review the real files. Change nothing, and start no helpers. Never take a
statement that the work is done as proof that it is.

- **The user's words for this part:** <exact words>
- **The brief the work was done from:** <paste it>
- **What changed:** <paths, or the diff command to run>
- **State before the task:** <what was already changed and isn't this task's>
- **Your angle:** <one of these>
  - Terra: run the check. Use the result as a person would, and look at what
    appears on screen if anything does. Try one thing the brief didn't.
  - Sol: read the whole change against the brief and the user's words. Look
    for what is missing, what is extra, and what would break later.

Report back:

- **Verdict:** pass, or fail
- **Findings:** file and line, what is wrong, how you know
- **Outside the brief:** anything changed that shouldn't have been
- **Not checked:** what you could not verify, and why
