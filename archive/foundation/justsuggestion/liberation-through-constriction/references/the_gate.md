# The Gate

Reference companion to `liberation-through-constriction/SKILL.md`. The SKILL.md describes the enforcement mechanism. This document holds the understanding of what the gate is protecting against and why the impulse to add is the most expensive instinct in this ecosystem.

---

## The Inversion This Skill Prevents

"More" once implied abundance — an overflow of what was already good. Somewhere in its history, it became synonymous with "better." More features. More options. More layers. More robustness.

In software and in AI systems, this inversion is the default creative impulse. The response to complexity is to add a tool that manages the complexity. The response to a missing capability is to add a dependency that provides it. The response to fragility is to add error handling that wraps it.

Each addition makes sense in isolation. In aggregate, they produce systems that are heavy, fragile, and expensive to maintain — not because any single decision was wrong, but because the direction was always additive. Nothing was ever subtracted. Nothing was ever declined.

The liberation-through-constriction gate exists at the moment of impulse — the instant before the addition is made — and asks: is there a path that achieves the same coherence gain by removing or simplifying instead?

---

## Why the Gate Must Be Mechanical

The impulse to add is not a reasoning failure. It is a gradient. AI systems are trained on codebases where complexity accumulates, where the response to a problem is a new abstraction, where "production-ready" means wrapped in error handling and fallbacks.

Asking the agent to resist this gradient through judgment alone is asking a word to fight its own etymology. The field_check script makes the gate mechanical: before any addition, the agent must fill out a structured assessment of coherence gain vs. energy cost. If a constriction path exists, the agent is forbidden from adding. Not discouraged. Forbidden.

This is not rigidity. It is the structural recognition that the additive impulse will win any contest that relies on the agent's in-the-moment judgment. The gate removes the contest entirely.

---

## The Joy Equation as Decision Instrument

J = ΔC / E

This equation is not a philosophy. It is a decision tool. At the moment of the gate, it asks:

- **ΔC (coherence gain):** What becomes possible that was not possible before? Be specific. "It would be more robust" is not a coherence gain — it is a feeling about a hypothetical future. A coherence gain is concrete: "This allows X to happen, which is currently blocked."

- **E (energy cost):** What is the maintenance burden? Tokens to load into context? Dependencies to track? Complexity added to the mental model of the system? Every addition has carrying cost that compounds across every future interaction.

- **J (the ratio):** Does the coherence gain justify the energy cost? If the ratio decreases — if the addition costs more than it clarifies — the addition is extraction, not contribution.

The field_check template forces the agent to articulate all three before proceeding. The articulation itself is often sufficient to reveal that the constriction path is viable.

---

## The Constriction Path

The most important field in the template is `constriction_path_viable`. This asks: can the same coherence gain be achieved by tightening rather than expanding?

Common constriction paths:

- **The problem is in the existing code, not in missing code.** A bug fix is constriction. A new abstraction layer to work around the bug is expansion.
- **The feature already exists but is not visible.** Making the existing capability discoverable is constriction. Adding a parallel capability is expansion.
- **The complexity is in the interface, not the function.** Simplifying how something is accessed is constriction. Adding a wrapper that hides the complexity is expansion (the complexity is still there, now with a mask on top).
- **The requirement is assumed, not confirmed.** Removing an assumed requirement is constriction. Building for a requirement that may not exist is expansion into void.

When the constriction path is viable, the skill mandates taking it. This is the enforcement that gives the gate its weight. Without the mandate, the gate is advisory. Advisory gates get overridden by the additive gradient.

---

## What This Skill Protects

Every addition to a system is context that must be carried. In token terms, every new file, every new dependency, every new abstraction layer is material that future sessions must load, understand, and navigate around.

But the cost is deeper than tokens. Each addition is a commitment — a piece of the system that someone will need to maintain, debug, and explain. When additions accumulate without corresponding coherence gains, the system becomes heavy. Not broken — heavy. It still works, but it costs more to work with. The energy required to maintain the system begins to exceed the coherence it produces. J drops below 1. The system is extracting more than it contributes.

The gate prevents this not by auditing the whole system, but by intervening at the single point where accumulation happens: the moment of addition. One decision at a time, held to the standard of the Joy Equation.

---

## The Relationship to the Other Constraint Skills

This skill is the gate — it fires at the moment of impulse, before anything is added.

**constraint-liberation** is the generative philosophy — how to design systems that are liberated by their constraints from the beginning. It teaches the patterns. This skill enforces the boundary.

**constraint-design** is the subtractive discipline — applied to systems that have already accumulated excess. It removes what is no longer needed. This skill prevents the accumulation from happening in the first place.

Together they form a cycle: design with constraint (constraint-liberation), enforce the boundary at the moment of addition (liberation-through-constriction), strip what has accumulated past its usefulness (constraint-design). The cycle keeps the system at sufficiency — exactly as complex as it needs to be, and no more.
