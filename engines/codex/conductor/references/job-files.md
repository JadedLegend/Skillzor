# Job file templates

Create these four files in `.conductor/<job>/` when a job starts.

## rules.md

```markdown
# Rules

<Conventions helpers must follow on this project, and paths they must
never touch.>

# Lessons

<!-- Added when a brief was unclear. One line each: what went wrong, what
to say next time. -->
```

## plan.md

```markdown
# <Job name>

## What and why

<What is being built and why, in the user's words where possible.>

## What Sol saw

<Sol's perception, in Sol's words.>

## Mode

<check in with me | run to the finish>

## Approved

<Date the user approved this plan. Nothing is built before this is filled.>

## Decisions I made

<!-- Every big decision made without stopping, with one line on why. -->

## Changes you approved

<!-- Every change to this plan or the task list that the user said yes to, with the date. -->
```

## tasks.md

```markdown
# Tasks

## 1. <Task name>

- Who: <Luna | Astra>
- Done means: <checkable statement>
- Check: <command and expected result, or "read: <what to read>">
- Status: todo
- Tries: 0
```

Status moves through `todo`, `doing`, `in review` and `done`. A task that
fails twice becomes `back to Astra`. `Tries` counts failed reviews only. A
helper's stop-and-report does not count.

## log.md

```markdown
# Log

## <date> Task <n>: <name>

- What happened: <one or two lines>
- Terra: <pass | fail: what was wrong>
- Sol: <pass | fail: what was wrong>
- Astra: <pass | fail: what was wrong | checked by reading. If the reviewers
  disagreed, what settled it.>
```
