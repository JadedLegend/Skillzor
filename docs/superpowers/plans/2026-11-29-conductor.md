# Conductor Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Write the `conductor` skill for the Skillzor plugin, so that Opus plans, does the hard tasks, and checks every task a Sonnet or Haiku helper carries out.

**Architecture:** The skill is one short `SKILL.md` that holds the loop, plus two reference files: the brief template, and templates for the four job files. It is written in `engines/claude/conductor/`, tried once for real, and then zipped so the Author can add it to the Skillzor plugin.

**Tech Stack:** Markdown. Claude Code's subagent tool with `model: "sonnet"` / `"haiku"`.

**Spec:** `docs/superpowers/specs/2026-11-28-conductor-design.md`

## Global Constraints

- Match the existing Skillzor plugin skills (see `skillzor-artifacts/skillzor-0.1.0.zip`, e.g. `skillzor/skills/matter-before-meaning/SKILL.md`):
  - frontmatter with only `name` and `description`
  - a description that says what the skill does and "Use when …" in plain words
  - plain, short prose
- `SKILL.md` is at most 120 lines. The Author found long documents a burden.
- No mention of PandaOS anywhere.
- The "hard to undo" list, exactly as the spec words it:
  - deleting or overwriting files that existed before the job
  - pushing or publishing
  - changing stored data
  - spending money
- Job files live in `.conductor/<job>/`, named `rules.md`, `plan.md`, `tasks.md` and `log.md`.
- Git: do not commit or merge without the Author's yes. Their preference is working on `main` with no ceremony.

## Review Focus

1. **A helper reports "done" but the change is wrong or missing.** Opus must catch this from the files, not the report. This is pinned in Task 3's trial.
2. **A session ends mid-job.** A new session must re-check half-finished tasks against the real files. This is pinned in Task 1's check and Task 3, step 5.
3. **A task with nothing to run** (pure writing). Opus checks by reading and logs it as "checked by reading". This is pinned in Task 1's check.
4. **"Run to the finish" mode meets a hard-to-undo action.** It must still stop. This is pinned in Task 1's check.
5. **A helper stops because the brief doesn't match.** This must not count as one of the two tries. This is pinned in Task 1's check.

---

### Task 1: `SKILL.md`

**Files:**
- Create: `engines/claude/conductor/SKILL.md`

**Interfaces:**
- Produces: the skill name `conductor`, and the references `references/brief.md` and `references/job-files.md`, which Task 2 creates.

- [ ] **Step 1: Write `SKILL.md`**

Frontmatter:

```yaml
name: conductor
description: "Lead a build as Opus: plan with the user, do the hard tasks yourself, hand clear tasks to Sonnet or Haiku helpers with written briefs, and check every task before moving on. Use when the user wants Opus to plan and review while cheaper models do the building, or asks to start or resume a conductor job."
```

The body covers, in this order. Each item is a few plain lines:

- **Plan:**
  - Write `plan.md` and `tasks.md`.
  - Mark every task as Opus, Sonnet or Haiku. Opus takes judgment work, Sonnet ordinary coding with a clear target, Haiku mechanical jobs.
- **Approve:**
  - Nothing is built before the user approves the plan.
  - The user picks a mode: "check in with me" or "run to the finish".
- **Each task, in order:**
  - Opus tasks: Opus does the task, then runs its check.
  - Helper tasks: write a brief from `references/brief.md`, then start the helper with the subagent tool and the task's model.
  - The brief carries everything the helper needs. Don't point the helper at `plan.md`.
  - Review: open the real change and run the check. Never pass a task on the helper's report alone.
  - Nothing to run: check by reading, and log it as "checked by reading".
  - Fails twice: Opus takes the task over.
  - A helper's stop-and-report because the brief doesn't match is not a failure. Fix the brief and resend.
- **Teach:** when a failure came from an unclear brief, write the lesson to `rules.md`.
- **Big decisions:**
  - The four kinds: leaving the plan, changing what the user sees in a way the plan didn't say, hard to undo, new cost.
  - "Check in with me" mode stops at them.
  - "Run to the finish" mode logs them under "Decisions I made".
  - Hard-to-undo actions (the exact list in Global Constraints) stop in both modes.
- **Resume:**
  - If `.conductor/<job>/` exists, offer to pick it up.
  - Re-check every task marked `doing` or `in review` against the real files before continuing.
- **Finish:**
  - Check the whole build against `plan.md`.
  - Report what was built, "Decisions I made", which tasks were checked by reading, and anything unverified.

- [ ] **Step 2: Check it**

Run:

```bash
cd engines/claude/conductor
wc -l SKILL.md
grep -ci pandaos SKILL.md
for s in "checked by reading" "twice" "not a failure" "rules.md" "doing" "in review" "Decisions I made" "pushing or publishing" "spending money" "references/brief.md" "references/job-files.md"; do
  grep -qi "$s" SKILL.md && echo "ok: $s" || echo "MISSING: $s"
done
```

Expected:
- The line count is 120 or less.
- The `pandaos` count is `0`.
- Every term prints `ok`.

Then read the whole file once, as the helper-less Opus would, and fix anything that reads as two instructions in tension.

---

### Task 2: Reference files

**Files:**
- Create: `engines/claude/conductor/references/brief.md`
- Create: `engines/claude/conductor/references/job-files.md`

**Interfaces:**
- Consumes: the paths named in `SKILL.md` (Task 1).
- Produces: the brief headings that Task 3's helper briefs use.

- [ ] **Step 1: Write `references/brief.md`**

It is a fill-in template. Use these headings, in this order:

- `Goal`
- `Files to change`
- `Do not touch`
- `Done means`
- `Check to run`
- `Rules`
- `Stop and report if`
- `Report back`

Under `Stop and report if`, prefill: "what you find doesn't match this brief, or the task is bigger than described".

Under `Report back`, prefill three things: what changed (paths), what the check showed, and anything that didn't fit.

Add one line for the helper at the top: "Follow this brief exactly. If anything is unclear, stop and report instead of guessing."

- [ ] **Step 2: Write `references/job-files.md`**

It holds four short templates, one heading each.

- **`rules.md`** has two sections: `Rules` and `Lessons`.
- **`plan.md`** has four sections:
  - `What and why`, in the user's words
  - `Mode`
  - `Approved`, with the date
  - `Decisions I made`
- **`tasks.md`** has one block per task with these fields:
  - `Who`: Opus, Sonnet or Haiku
  - `Done means`
  - `Check`
  - `Status`: `todo`, `doing`, `in review`, `done` or `back to Opus`
  - `Tries`
- **`log.md`** has dated entries. Each entry covers the task, what happened, and the review result.

- [ ] **Step 3: Check them**

Run:

```bash
cd engines/claude/conductor/references
for h in "Goal" "Files to change" "Do not touch" "Done means" "Check to run" "Rules" "Stop and report if" "Report back"; do grep -q "$h" brief.md && echo "ok: $h" || echo "MISSING: $h"; done
for h in "rules.md" "plan.md" "tasks.md" "log.md" "Lessons" "Decisions I made" "back to Opus" "Tries"; do grep -q "$h" job-files.md && echo "ok: $h" || echo "MISSING: $h"; done
```

Expected: every line prints `ok`.

---

### Task 3: Trial run

**Files:**
- Create (throwaway, outside the repo): a scratch project in this session's scratchpad.

**Interfaces:**
- Consumes: the skill from Tasks 1 and 2.

- [ ] **Step 1: Set up a tiny job**

In the scratchpad, make a small project with one file, `notes.py`, that has a `word_count(text)` function. The job has two tasks:

- **Haiku task:** add a docstring to `word_count`.
- **Opus task:** add `top_words(text, n)`. It returns the `n` most common words, ties broken alphabetically, case-insensitive. Its check is a short `python -c` assert.

- [ ] **Step 2: Run the loop by following `SKILL.md` exactly**

Write the four job files from the templates. Do the Opus task yourself. Send the Haiku task with a brief that is **deliberately missing** `Do not touch`. Also have the brief ask the helper to change a second file that doesn't exist, so the helper should stop and report.

- [ ] **Step 3: Force one failed review**

Send a clean brief. Before reviewing, edit the helper's change to break it, for example by removing the docstring. Review from the files, record the failure in `log.md`, and resend.

- [ ] **Step 4: Check the trail**

Expected in the job files:

- `tasks.md` shows both tasks `done`, and the Haiku task with `Tries: 2`.
- `log.md` shows the helper's stop-and-report, **not** counted as a try.
- `log.md` shows the failed review, found from the file and not the report.
- `rules.md` has a `Lessons` entry about the missing `Do not touch`.

- [ ] **Step 5: Check resume**

Set one task back to `in review` by hand. Start a fresh helper-less read of `SKILL.md`'s resume section and confirm it says to re-check that task against the file.

Write a short note at the end of the trial: what worked, and any line in `SKILL.md` that had to be read twice to follow. Fix those lines in `SKILL.md`, then re-run Task 1, step 2.

---

### Task 4: Package and hand over

**Files:**
- Create: `skillzor-artifacts/conductor-skill.zip`, holding the folder `conductor/` with `SKILL.md` and `references/`.

- [ ] **Step 1: Zip the skill folder**

Run from `engines/claude/`:

```bash
python -c "import shutil; shutil.make_archive('../../skillzor-artifacts/conductor-skill', 'zip', '.', 'conductor')"
```

Expected: `unzip -l skillzor-artifacts/conductor-skill.zip` lists these three files:

- `conductor/SKILL.md`
- `conductor/references/brief.md`
- `conductor/references/job-files.md`

- [ ] **Step 2: Hand it to the Author**

Tell the Author:

- where the zip and the source folder are
- what the trial showed
- that they add it to the Skillzor plugin through Customize

Ask whether to commit, and whether to bring it into `main`. Do neither without a yes.
