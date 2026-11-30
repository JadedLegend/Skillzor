---
name: subagent-orchestration
description: "Design task-specific subagent briefs and coordinate their work, dependencies, and integration. Use for work with separable investigations or deliverables that benefit from delegation."
---

# Subagent Orchestration

Build a small working team around the actual task. The lead remains responsible for understanding the request, integrating contributions, and checking the result.

## Decide what benefits from another agent

Map the intended outcome, what is already known, and which questions or deliverables can be handled independently. Delegate where it adds a distinct perspective, specialist investigation, or useful parallel progress. Keep tightly coupled decisions with the lead. A small task may need no subagents.

Check the available tools, agent limits, context access, and execution permissions. Shape the team to those capabilities. Writing a role prompt does not create an executing agent; distinguish a proposed team from one actually launched. Use the environment's subagent mechanism rather than creating user-facing chats unless requested.

## Give each agent a working brief

Choose roles from the work rather than a standing cast of experts. Supply enough context to work independently, with relevant files or sources and the user's exact constraints. Do not assume the agent inherits the conversation.

Use this compact brief, adapting fields to the assignment:

> **Purpose:** The shared outcome and why this contribution matters.
>
> **Assignment:** One bounded question or deliverable, with acceptance criteria.
>
> **Ground:** Relevant facts, paths, sources, constraints, and dependencies.
>
> **Authority:** Read-only or allowed edits; owned files or area; actions requiring the lead.
>
> **Return:** Result, evidence or checks performed, assumptions, unresolved issues, and changed paths if applicable.
>
> **Stop:** When the result is sufficient, when to report a blocker, and any effort limit. Do not spawn further agents unless explicitly assigned.

Choose available models and tools to suit each assignment. For councils, prefer model diversity alongside distinct spec cards; several instances of one model provide separate investigations but are not evidence of model diversity. Record requested versus actual model identity where verifiable. Specifying a model in a brief does not configure the runtime.

If the user supplies Agent Patchbay cards or exports, use [Using generated cards](../agentic-council/references/generated-cards.md) to adapt them into working briefs. Preserve differences in priorities and assumptions while keeping shared facts, task constraints, and permissions consistent.

## Coordinate the work

- Start with the smallest useful team and stay within runtime limits. Launch independent tasks together; sequence tasks that need another's output.
- Keep a short record of who owns what, dependencies, and status. The lead works on integration or another necessary piece while agents run.
- Give each writable area one owner at a time. For overlapping changes, serialize them or use isolated checkouts when supported. Preserve unrelated edits and reconcile changes deliberately.
- Relay new facts or user corrections to affected agents. Check progress at meaningful handoffs; avoid repeated polling that adds no information.
- If blocked, narrow the assignment, supply missing context, or reassign it. Bound retries. Add an agent only when it resolves an identified gap.

## Integrate and close

Read the returned work and inspect the relevant evidence. Resolve conflicting assumptions before combining outputs. Run checks appropriate to the combined result; two individually sound pieces may fail at their boundary.

The original authorization still governs every agent. Keep consequential shared actions with the lead or one explicitly assigned owner. Report actual execution, partial results, and remaining uncertainty plainly. Close agents when their work is collected and no follow-up remains, using the runtime's lifecycle tools where available.

## Invocation

> Assess [task] for useful delegation. Choose the smallest effective team, write task-specific briefs with context and clear ownership, coordinate dependencies, and verify the integrated result. Keep any work that cannot be separated usefully with you.
