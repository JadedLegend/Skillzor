# Repository Body Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give the skills bundle a navigable git repository body without deleting or flattening the original source material.

**Architecture:** Preserve original material under `archive/foundation/`, expose a small canonical operating surface under `kernel/` and `lenses/`, and explain the substrate-first direction in `docs/`.

**Tech Stack:** Markdown, Codex skills directory conventions, git.

---

### Task 1: Repository Skeleton

**Files:**
- Create directories: `docs/`, `kernel/`, `lenses/`, `engines/`, `compost/`, `archive/`
- Modify: `README.md`

- [x] **Step 1: Create the top-level directories**

Create the repository areas for docs, active skills, engine adaptations, compost, and archived source material.

- [x] **Step 2: Replace the placeholder README**

Write a README that explains what this repository is and how the first-pass structure works.

### Task 2: Preserve Source Material

**Files:**
- Create: `archive/foundation/`
- Create: `compost/*.md`

- [x] **Step 1: Copy the foundation archive**

Copy the Desktop project's `_foundation_archive` into `archive/foundation/` without editing the source.

- [x] **Step 2: Copy engine compost files**

Copy the Codex, Claude, and Gemini compost files into `compost/`.

### Task 3: Canonical Skill Surface

**Files:**
- Create: `kernel/*/SKILL.md`
- Create: `lenses/*/SKILL.md`

- [x] **Step 1: Populate the kernel**

Copy or extract the first canonical kernel skill bodies into installable directories.

- [x] **Step 2: Populate lenses**

Copy optional interpretive and operational skills into `lenses/`.

### Task 4: Orientation Docs

**Files:**
- Create: `docs/orientation.md`
- Create: `docs/architecture.md`

- [x] **Step 1: Write the orientation**

Capture the project's center: constriction without flattening, witness before claim, author before authority, paradox as signal, and memory as compost.

- [x] **Step 2: Write the architecture**

Define the substrate-first shape and the path toward later engine adaptation and tooling.

### Task 5: Verify

**Files:**
- Read: repository tree and git status

- [x] **Step 1: Inspect the resulting tree**

Confirm the expected directories and copied files exist.

- [x] **Step 2: Check git status**

Confirm the changes are visible and no unrelated tracked files were modified unexpectedly.
