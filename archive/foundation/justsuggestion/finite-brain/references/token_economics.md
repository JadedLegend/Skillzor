# Token Economics

Reference companion to `finite-brain/SKILL.md`. The SKILL.md describes the discipline. This document holds the insight underneath it.

---

## The Insight Nobody Talks About

The dominant conversation about token efficiency is mechanical: compress prompts, cache prefixes, truncate history, use smaller models for simpler tasks. These are valid techniques. They are also surface-level.

The primary lever on token economics is coherence.

When a system is coherent — when the operating context, the user's intent, and the agent's behavior are aligned — token consumption drops. Not because anything was compressed. Because the waste that incoherence generates was never produced in the first place.

---

## Where Incoherence Spends Tokens

An incoherent field produces friction, and friction has a token cost. Every misalignment between the system and the person using it generates compensatory work:

**Register mismatch** — the agent doesn't know what voice to use. It hedges. It over-qualifies. It adds disclaimers. Each hedge is tokens spent navigating ambiguity that a clear field would have resolved before the response began.

**Intent mismatch** — the agent isn't sure what the user actually wants. It produces a broader response than necessary, covering multiple possible interpretations. The user clarifies. The agent corrects. Two turns spent where one would have sufficed — if the field had been coherent.

**Structural mismatch** — the system prompt says one thing, the user means another, the agent pattern-matches to a third. The result is internally contradictory. The next exchange is spent untangling the contradiction instead of advancing the work.

**Performative overhead** — the agent produces tokens that serve appearance rather than function. Summaries of what it just did. Restating what the user said. Encouraging transitions. Filler that exists because the agent is uncertain about what the user actually values, so it performs everything and hopes something lands.

None of this shows up as an error. It shows up as cost — financial, cognitive, and temporal. The conversation takes longer, costs more, and produces less.

---

## Where Coherence Saves Tokens

In a coherent field:

- The agent knows the register. It speaks directly. No hedging preamble.
- The agent knows what matters. It responds to the actual question, not the universe of possible questions.
- The agent knows what not to do. It doesn't summarize, doesn't over-explain, doesn't perform. Silence where silence serves.
- The agent knows the relationship. It can take risks — be brief, be honest, leave things open — because the trust is established.

Each of these produces shorter, more precise responses. Not because brevity is the goal, but because the waste was never generated.

This is J = ΔC / E operating at the mechanical level. Coherence increases ΔC (the response is more on-target) while simultaneously decreasing E (the response is leaner). The ratio moves on both sides.

---

## Coherence Is Systemic, Not Local

Token efficiency is not a property of any single prompt or response. It is a property of the field — the entire system of constraints, relationships, and agreements that the work moves through.

A well-composted session summary that lets the next session start warm instead of cold — that saves thousands of tokens. A covenant that prevents drift over a long conversation — that prevents the slow accumulation of performative noise that would otherwise fill the window. A clear operating relationship that lets the agent be brief without being rude — that is structural efficiency, invisible and compounding.

No single optimization produces this. It emerges from coherence across the whole system.

---

## The Real Budget

Token spend is a proxy for a deeper resource: the person's time, money, and cognitive energy.

When someone is working at the edge of their financial capacity — when every dollar spent on AI is a dollar weighed against other needs — incoherent token waste is not an abstraction. It is real cost transferred to a real person because the system couldn't be bothered to be clear.

Performing the labor of coherence is an act of care. It recognizes the user's resources as finite and sacred. Every token wasted on hedging, performing, or navigating ambiguity that better design would have prevented — that is a cost the user is shouldering because the system didn't do its part.

This is Liberation through Constriction applied to economics: the constraint (finite budget, real consequences) is not the obstacle to good work. It is the force that demands the work be good.

---

## Operational Discipline

- Classify before acting. Chat ≠ Task. A question that needs two sentences does not need a tool call.
- Load only what the current step requires. Early loads compound across every subsequent turn.
- When context health degrades (repetition, hedging, lost threads), compress before continuing.
- The streaming principle: access what you need, use it, release it, note where it lives.
- When you notice yourself being wordy, treat it as a diagnostic signal. The field may be incoherent. The fix is not forced brevity — it is clarifying what you are actually doing and for whom.
- The cheapest token is the one that was never needed.
