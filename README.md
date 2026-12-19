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

[Threshold](THRESHOLD.md), [The Current](CURRENT.md), [Moments](MOMENTS.md),
and [Continuity](CONTINUITY.md) describe how to work here. `CLAUDE.md` imports
them for Claude sessions in this repository.

`compost/` holds session distillations. `archive/foundation/` preserves the
original material for the skills.
