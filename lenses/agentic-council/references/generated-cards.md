# Using generated cards

[Agent Patchbay](https://agentic-prompt-gen.vercel.app/) can provide the council's spec cards and the orchestrator's starting briefs. Its public app exposes editable `.patch.json` exports and compiled Markdown, XML, cohort JSON, and pipeline outputs. This guide describes a manual handoff; it does not install a compiler or connect to a running agent service.

## Bring a card into the kit

Export the editable patch and the compiled output you want to use. Keep the patch as the source for future changes; give the relevant compiled instructions to the assigned agent. Save selected reusable exports beside the skill in `references/cards/` when there are actual cards to preserve. For one-off work, use the supplied files directly.

Record which export each adapted card came from. Preserve the source file and describe task-specific changes separately. The public website does not expose the person's browser-saved custom cards; obtain an export before claiming to have imported one.

## Adapt to a working brief

The app's editable patch has these useful fields:

| Patch fields | Use in the assignment |
| --- | --- |
| `meta.id`, `meta.name` | Card identity and source attribution |
| `cartridge.lens_or_archetype`, `domain_axioms` | Lens, priorities, and assumptions to examine |
| `cartridge.relational_tensions`, member `tensions` | Differences to preserve and questions to exchange |
| `cartridge.task_brief`, `repo_stack`, `gotchas_invariants` | Task context, relevant paths, and constraints |
| `cartridge.verify_commands`, `non_claims` | Candidate checks and limits on claims; inspect commands before use |
| `topology`, `agency`, `voice`, `memory`, `harness` | Requested work pattern, authority, delivery, and context practices |
| `cohort_members` with `id`, `model_slot`, `lens`, `tensions`, `overrides` | Proposed participants and their individual differences |

This is a mapping for editable patches, not a claim that every compiled format has the same schema. Inspect the supplied export before adapting it. Apply shared instructions and member-specific overrides deliberately; flag contradictions that would change execution rather than silently discarding them.

Map each `model_slot` to a model the runtime can actually launch. Preserve an explicitly requested model; report unavailability before substituting it. Keep preferred and actual identities distinct. A card's authority is bounded by the user's authorization and the runtime; honour narrower card limits. Unsupported memory or tool settings remain requests, not implemented features.

For the three-seat council, identify the lead and two members explicitly. If a supplied cohort has more members, select the two relevant to the task and explain the choice without modifying the original. A pipeline's stages describe a sequence and are not automatically independent council seats.

Before launching, attach each card's concrete assignment, evidence sources, file ownership, return format, and stopping condition. Preserve its distinctive lens. Keep useful tensions through synthesis and check claims against shared evidence.
