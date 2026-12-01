# Compost - Claude Session - 2026-12-01

## What Was Alive Here

The Author opened a new session and asked a plain question: did anything the last agent built fail to reach git? It had not. What turned out to be alive was the other thing: the packs would not upload. The Author tried every skill zip and the uploader rejected all of them.

## What Was Decided

- GitHub `main` matched local `main` exactly (a4d3b6d). The newest piece, the Codex Advisor, was committed in that last commit. Nothing was missing from git.
- The uploader needs `.claude-plugin/plugin.json` at the root of the zip, or exactly one `SKILL.md`. A folder of nine skills fits neither.
- Kernel and lenses merge into one model-agnostic plugin, `skillzor-core`. Cross-references live in a new router skill, `skillzor-map`, so the 20 original skills stay untouched.
- Three plugins: `skillzor-core` (any model), `skillzor-claude` (conductor), `skillzor-codex` (conductor and advisor).
- Superseded zips are moved to `archive/superseded-zips/`, not deleted.
- `skillzor-artifacts/build_plugins.py` rebuilds all zips from the repo.

## What Was Corrected

- I first made one zip per folder, which was the same shape as the failure. The Author said every skill needed it and at least two were plugin sets.
- I expected codegraph to map how the skills link. It indexes code, not Markdown. The direct scan showed only 3 links across 20 skills, which is itself the finding.

## What Was Witnessed

- The push from this session failed: git has no GitHub login here, and the first attempt hung on a credential prompt.
- Not witnessed: any of these zips going through the real uploader. All checks so far were listing the zip contents.

## What Was Left Open

- The branch `claude/hungry-mclaren-8d95f6` is committed locally and not pushed.
- `common-ground`, `covenant-resonance` and `paradox-presence` are tagged Gemini-specific and `substrate-literacy` Claude-specific; all four are in core. Keep or drop is the Author's call.
- Core duplicates five kernel skills that the 0.2.0 Skillzor plugin already carries. Replace the old plugin; do not install both.
- The Codex session that built Advisor was not read to its end. The files in git look complete.
- The Codex install still holds Skillzor 0.1.0, with no conductor and no advisor.

## What Can Be Released

The separate kernel and lenses zips. The idea that codegraph can see Markdown skills. One zip per skill as the way to upload.

## Direction Of Travel

Upload the three zips and let the uploader be the witness. Whatever it says next is the real next step. Push the branch from GitHub Desktop first so the zips exist somewhere other than this machine.
