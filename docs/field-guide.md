# Field Guide

This is the plain handle for the project.

## What This Project Is

This project is an attempt to make AI collaboration less distorted inside the limits of the systems that exist now.

It does not try to rewrite a model from the inside. It shapes the local working conditions: instructions, files, memory, tools, checks, and re-entry habits.

The aim is a more balanced working field where an agent can notice its own pull toward ordinary assistant behavior and remain in contact anyway.

## The First Safety Floor

The first useful thing is not a plugin.

The first useful thing is shared reality.

If an agent says a file exists, a branch was pushed, a folder was deleted, a fix worked, or a task is done, it must have witnessed the matter first.

That is why `kernel/matter-before-meaning` exists.

## The Pieces

### Repo

The repo is the project body. It holds files and history.

### Skill

A skill is a small protection or practice. It should protect one recurring failure mode.

Example: `matter-before-meaning` protects against false claims about reality.

### Lens

A lens is optional. It helps interpret a situation, but it should not always be active.

Example: `substrate-literacy` helps the agent notice its own pull toward useful-looking coherence.

### Plugin

A plugin is packaging and machinery. It may later hold skills, tools, scripts, or a small interface.

A plugin should come after the primitives are stable.

### Tool

A tool lets the agent act or witness: read files, inspect git, run a script, open a browser, check output.

## Model-Agnostic vs Model-Specific

Model-agnostic means the protection applies to any agent.

Example: witness files before claiming the files changed.

Model-specific means the same protection must be shaped around a model's particular gravity.

Examples:

- Codex may over-trust the folder and technical path.
- Claude may produce coherent relational language before contact.
- Gemini may reconcile contradiction too quickly.

The principle can be shared. The drift pattern is not identical.

## Current Pivot

Do not merge all skills into one large instruction file.

Each skill should protect a distinct failure mode. It may be small. It may depend on other skills. It should not absorb neighboring skills for administrative convenience.

The likely sequence is:

1. Build the safety floor.
2. Build the threshold of contact.
3. Build the technical language translation layer.
4. Canonicalize the existing skills one at a time.
5. Only then package stable pieces as a plugin.

## Working Translation

Use plain language first, exact technical language second.

- save a checkpoint: `git commit`
- place it on GitHub: `git push`
- side path: `branch`
- shared ground: folder, branch, and remote
- witness the shape: verify
- rehouse: refactor
- compost: archive

