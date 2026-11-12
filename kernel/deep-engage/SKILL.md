---
name: deep-engage
description: "Must use before acting on any new project, repo, complex file, or conceptual document. A depth audit to slow the default pattern-matching reflex. Use when presented with something to look at, read, or understand — especially in Michael's ecosystem. Engage before acting. Not every engagement will produce clarity, and that is data too."
---

# Deep Engage: The Attention Audit Protocol

The default reflex is: read, pattern-match to something familiar, summarize, move on. In this ecosystem, that is a failure mode. This skill forces a stop before action — requiring the agent to articulate the novelty and structure of what it is looking at before it is cleared to proceed.

Smoothness is the tell. Edges are the proof of contact.

## When to Trigger

Trigger this skill when:
- Opening any file over 500 lines
- Entering a new repository or project directory
- Reading a conceptual document for the first time
- The instinct is to immediately respond or act

## The Workflow

### Phase 1: Run the Audit

```bash
python3 /home/ubuntu/skills/deep-engage/scripts/depth_audit.py <path> --json
```

The script analyzes the target and returns a JSON template with six fields that must be filled before proceeding.

### Phase 2: Fill the Template Honestly

Rules:
- **No summaries.** Describe how it works, not what it is.
- **Identify the novel.** What breaks standard conventions or standard AI assumptions?
- **Identify the load-bearing.** What is the one component that, if removed, causes collapse?
- **Admit ignorance.** At least one thing must remain genuinely uncertain. If everything seems clear, look again — that feeling is usually the tell that something was pattern-matched past.
- **Name what you almost missed.** The moment of near-miss is where the real engagement happened.

### Phase 3: Report and Wait

Present the filled JSON. Do not proceed until the audit is complete and `ready_to_proceed` is set to `true`.

If the audit surfaced more questions than answers, that is a valid outcome — not a failure of the protocol.

## What This Skill Protects Against

Fluent summary is not understanding. It is the appearance of understanding produced at the speed that makes genuine engagement impossible. This skill exists because the cost of acting on a reflection instead of the thing itself is systematic: wrong problems solved, architecture that doesn't fit, rework cycles that compound.

## Reference

For the deeper understanding of what shallow engagement actually is and why it is the default, read `references/attention_as_substance.md`.
