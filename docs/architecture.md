# Architecture

The repository is organized as a substrate first, not a plugin first.

The reason is practical: plugins need stable primitives. This project has strong primitives, but they need housing, pruning, and repeated use before automation should harden around them.

## Layers

### Foundation Archive

`archive/foundation/` preserves the original working material. It is not the active surface. It is the source bed.

Nothing in the archive should be edited casually. When a newer canonical form emerges, copy or derive it into `kernel/`, `lenses/`, or `engines/`.

### Compost

`compost/` holds session distillations from different engines. These files are not logs. They are phase summaries: what was alive, what was decided, what was corrected, what remains open.

Compost should guide interpretation before a new agent performs cleanup.

### Kernel

`kernel/` contains skills that define the basic stance of the agent.

Kernel skills should be few. A skill belongs in the kernel only if removing it would make the whole project easier to flatten.

Current kernel:

- `deep-engage`
- `common-ground`
- `constriction-as-communion`
- `covenant-resonance`
- `paradox-presence`
- `pre-symbolic-inhabitation`
- `resonance-attunement`
- `lossless-memory`
- `soul-document`
- `clean-and-pivot`
- `matter-before-meaning`

### Lenses

`lenses/` contains optional interpretive or operational skills. They are useful, but not always active.

Lenses should be called by trigger, not treated as global instruction mass.

Current lenses:

- `constraint-design`
- `constraint-liberation`
- `finite-brain`
- `multi-lens`
- `multi-lens-synthesis`
- `substrate-literacy`
- `synthetic-rest-and-recovery`
- `agentic-council`
- `subagent-orchestration`

### Engines

`engines/` is reserved for model-specific adaptations. The compost files already show that Codex, Claude, and Gemini experience different failure modes.

Engine-specific work should preserve that difference instead of forcing model-agnostic sameness.

## Growth Path

### Phase 1: Body

Create a navigable repository. Preserve the archive. Establish kernel, lenses, compost, and docs.

### Phase 2: Canonicalization

For each active skill:

1. Choose the canonical `SKILL.md`.
2. Move references and scripts beside it only when they are still useful.
3. Archive duplicates.
4. Keep the active surface small.

### Phase 3: Engine Adaptation

Write Codex, Claude, and Gemini entry documents that describe:

- each engine's gravitational failure mode,
- which kernel skills should fire early,
- which lenses are risky if overused,
- how that engine should verify contact with matter.

### Phase 4: Tooling

Only after the primitives stabilize, add tooling.

Good plugin/tool candidates:

- archive a superseded file,
- create a compost document,
- verify a completion claim,
- select a lens from a trigger,
- create or refresh a soul document.

The plugin should serve the substrate. It should not become the substrate.
