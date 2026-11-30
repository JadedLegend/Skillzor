---
name: agentic-council
description: "Convene one lead agent and two subagents for review, building, ideation, or a difficult decision. Use when the user asks for a council or two independent perspectives would materially improve the work."
---

# Agentic Council

One lead, two subagents, one shared purpose. Give each a different question to investigate; let their contact with the work change the direction.

## Set the table

Name the task, relevant context, constraints, and what a useful outcome would look like. Check whether the environment can actually launch subagents. If it cannot, say so and offer a clearly labelled single-agent exploration through two lenses. Do not present imagined dialogue as independent agents.

The lead holds the user's intent, coordinates the work, and owns the final result. Choose two complementary briefs:

| Work | First subagent | Second subagent |
| --- | --- | --- |
| Review | Trace correctness and failure paths | Examine usability, assumptions, and fit with intent |
| Build | Implement a bounded component | Investigate interfaces and prepare independent checks |
| Ideate | Develop a promising direction | Explore a materially different direction and its tradeoffs |
| Decide | Make the strongest evidence-based case for one path | Examine alternatives, costs, and conditions that change the choice |

These are starting points. Give each agent a concrete contribution, not a personality or an obligation to disagree. For build work, assign separate file ownership; make reviewers read-only unless changes are explicitly assigned.

## Different models, distinct cards

Prefer different models across the three seats when available and appropriate to the task. Respect the user's model choices and resource limits. Record the requested model and the actual model when the runtime exposes it; if it cannot be verified, say unknown. If only one model is available, retain different briefs and disclose that limitation. A model name written in a prompt does not switch the executing model.

Give each seat a spec card: its lens, priorities, working assumptions, concerns it should test, evidence that would change its view, authority, and expected contribution. Keep the shared facts and task constraints consistent. Allow priorities and tentative interpretations to conflict: one card might protect exploratory freedom while another protects implementation reliability. Neither must endorse the lead's initial approach. Do not manufacture factual disagreement or require a skeptic to oppose a sound result.

Use supplied or generated cards when available. For Agent Patchbay exports, read [Using generated cards](references/generated-cards.md). Preserve meaningful differences when adapting them to this task.

## Work, then exchange

1. Give both subagents the same essential facts and success criteria, plus their distinct briefs. Ask for an independent first pass before sharing the lead's preferred answer or the other agent's conclusions.
2. While they work, the lead investigates shared context or does complementary work. Avoid doing the same assignment three times.
3. Read both returns. Ask each to address the strongest material concern from the other when the tools permit. Otherwise relay it faithfully. Use one focused exchange by default; continue only when a specific unresolved question warrants it.
4. Check consequential claims against files, sources, tests, or observable behaviour. Agreement can share the same blind spot; a vote is not verification.
5. Synthesize a recommendation or integrate the build. Keep useful dissent visible and say what evidence would resolve it. For ideation, preserve distinct possibilities when choosing would be premature.

## Bring it back

Return the useful result first, then the strongest supporting evidence, any unresolved tension, and the next practical step. Distinguish what each agent reported from what the lead verified. If one fails or is unavailable, name the missing perspective and proceed with the available evidence when sufficient.

The council shares the original task's permissions and limits. It does not authorize extra scope or further agents. Keep this council to one lead and two subagents; delegate no recursive spawning. Close subagents once their contributions and any needed follow-up are collected.

## Invocation

> Convene a council of you and two subagents for [task]. Prefer different available models and give each seat a distinct spec card, using supplied cards where available. Let priorities and assumptions differ. Gather independent first passes, exchange the strongest concerns, and return a grounded synthesis with useful disagreements intact. State which models actually participated and any model identities you could not verify.
