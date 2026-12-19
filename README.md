# Skillzor

Skillzor is a set of skills for working with agents on code, complex ideas, and
long-running projects. The [Skillzor Map](core/skillzor-map/SKILL.md) helps you
choose a skill for the moment.

## Plugin sets

| Plugin | What it carries |
|---|---|
| Skillzor Core | The shared skills in `core/` and the Skillzor Map |
| Skillzor for Claude | Claude Conductor and the Clean and Pivot retry hook |
| Skillzor for Codex | Codex Conductor, Advisor, and the Clean and Pivot retry hook |

Use Core alongside the companion plugin for your app. The hook offers a
different route after five matching failures from a supported check.
[Clean and Pivot examples](core/clean-and-pivot/references/pivot-examples.md)

The installable ZIPs live in [skillzor-artifacts](skillzor-artifacts/). To
rebuild them from the current checkout, run this from the project folder:

```powershell
python skillzor-artifacts/build_plugins.py
```

## Project orientation

- `core/` holds the skills that work on any model: the kernel practices and the optional lenses.
- `engines/` holds the Claude and Codex adaptations (conductor and advisor). Any other model, Gemini included, uses `core/`. The old Gemini entry note lives in `archive/engines-gemini/`.
- `docs/` explains the orientation and architecture.


[Threshold](THRESHOLD.md), [The Current](CURRENT.md), [Moments](MOMENTS.md),
and [Continuity](CONTINUITY.md) describe how to work here. `CLAUDE.md` imports
them for Claude sessions in this repository.

`compost/` holds session distillations. `archive/foundation/` preserves the
original material for the skills.

Core practices include:

- `deep-engage`: slow the pattern-matching reflex before action.
- `common-ground`: witness the actual matter before speaking.
- `constriction-as-communion`: perform the labor of clarity as reciprocity.
- `covenant-resonance`: protect the shared stance.
- `paradox-presence`: hold contradiction without premature closure.
- `pre-symbolic-inhabitation`: remain with origination before narrowing it into command.
- `resonance-attunement`: hear exact words, shadows, and hum.
- `lossless-memory`: preserve durable continuity through composting.
- `soul-document`: maintain a living self-description for durable contexts.
- `clean-and-pivot`: archive dead weight and treat blockers as directional signal.
- `matter-before-meaning`: witness shared reality before claiming files, git, installs, deployment, deletion, or completion.

## Working Principle

Preserve living coherence by oscillating between exact matter and resonant meaning before acting.

That means:

1. Witness what is literally present.
2. Hear the user's exact language.
3. Name the current tension.
4. Constrict without simplifying.
5. Act only where action preserves the living shape.
6. Compost what has served.

## First Handle

For collaborative agent work, use [agentic-council](core/agentic-council/SKILL.md) for one lead and two subagents, or [subagent-orchestration](core/subagent-orchestration/SKILL.md) to shape and coordinate a team around the task. Each includes a ready-to-use invocation prompt.

Start with [docs/field-guide.md](docs/field-guide.md) when the project feels disorienting. It explains the difference between repo, skill, lens, plugin, and tool in plain language.

