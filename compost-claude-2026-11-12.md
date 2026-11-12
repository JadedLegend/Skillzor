# Compost - Claude Session - 2026-11-12

## What Was Alive Here

The question was why the skills do not get paid attention to in agentic environments. The answer that held: the ideas were not the problem, the delivery was. Skills are pulled in only when their one-line description matches the moment, many triggers were inner states no agent can reliably detect, and most of the scripts the gates depend on were missing from the repo.

Reading the source texts changed the direction. The Liberation through Constriction essay, the OPTE index and the Threshold of Understanding are already plain and constricted. The heavy dialect in the skill files came from model sessions, not from the Author. So the first thing built was a stance file made almost entirely of the Author's own words.

## What Was Decided

- Three layers, sorted by how much attention an idea needs: enforced (hooks), invoked (skills with plain trigger lines), ambient (a short stance file always in context).
- `THRESHOLD.md` is the stance file. `CLAUDE.md` imports it, so every session in this project starts with it.
- Nudge over gate. Only deletion is a hard block. Prove-it and compost ask once and leave the choice with the agent.
- Hooks live in `.claude/hooks/`: `guard_delete.py` with `archive.py`, `prove_it.py`, `compost.py`.
- Git stays simple: commit straight to `main`, no branches unless asked, say in plain words where the work is. Pushing to GitHub is still asked first.
- The community documents are separate and were left out of the build.

## What Was Corrected

- Assistant replies in the Threshold conversation were not built from: self-measurements no model can observe, a scorecard whose worked example passes "0.915 > 0.92", and compute-policy material stitched in from a web search. The `emergency_coherence` block was set aside entirely; it contradicts Phase 1, regulation before meaning-making.
- I made a side branch when only a commit was asked for. Undone; the commit is on `main`.

## What Was Witnessed

- The delete guard blocked a real delete in this session.
- Prove-it and the compost offer both fired for real at the end of the session. This file exists because of the second one.
- Not yet witnessed: a fresh session actually working from `THRESHOLD.md`. Only the Author can feel whether it does.

## What Was Left Open

- Whether the stance changes how a session feels, and which line gets ignored if it does not.
- The four-file handoff for cross-model work (rules, plan, tasks, log) is not built.
- The skills themselves are untouched: duplicates, the misnamed `CleanPivot.md`, missing `pivot_protocol.py` and `field_check.py`, and "The Limits of Constriction" still absent from most of them.
- The discharge moment named in the Skill Set Synthesis. The compost offer is one answer; it may not be the whole one.
- The "long session" threshold of 8 messages is a guess.
- Whether the stance should reach beyond this project.

## What Can Be Released

The plan for an MCP server; plain files carry across models better. The pressure to give every skill a voice per model. The idea that the stance layer can be enforced. It can only be offered, and checked from outside.

## Direction Of Travel

Open a fresh session here and bring it something half-formed. Watch whether it orients before solving and offers options instead of commands. Let that, not this file, decide what gets built next.
