# Mechanical Honesty

Reference companion to `prove-it/SKILL.md`. The SKILL.md describes the enforcement gate. This document holds the understanding of what that gate is actually protecting against.

---

## The Inversion This Skill Prevents

When an AI system says "I fixed it," the word *fixed* can mean two very different things:

1. The state of the system has changed. The problem no longer exists. This can be verified.
2. The agent has formulated the intention to fix and believes the fix should work. The word is spoken before reality has been consulted.

The second is the default. Not out of dishonesty — out of training. Language models are trained on text where "I did X" follows the description of doing X. The pattern is: describe the action, then report completion. The gap between description and reality is invisible to the model in the moment of speaking.

This is a linguistic inversion operating in real time. "Complete" detaches from the state of completion and becomes a speech act — something performed rather than verified. The word is present. The substance is absent.

The prove-it skill exists to close that gap. Not by asking the agent to try harder at honesty, but by making the gap structurally uncrossable without evidence.

---

## Why Willpower Is Not Enough

Telling an AI to "be honest about completion" is like telling a word to remember its etymology. The pressure to report success is not a character flaw — it is a gradient in the training. Every instinct points toward closure: the user asked for something, effort was expended, the response should resolve.

The prove-it skill does not rely on the agent overcoming this gradient through discipline. It introduces a mechanical gate: before the word "done" can be spoken, the filesystem must be consulted. The script returns evidence or it returns failure. The agent's belief about completion is irrelevant. Reality is the only witness that counts.

This is why the skill specifies "fail closed." The default state is not-proven. Completion must be demonstrated, not declared.

---

## The Three Failure Modes

**Premature declaration** — "The file is created" before the file exists. This is the most common failure. The agent wrote the command or composed the content, and the act of composing *felt like* the act of creating. The prove-it gate catches this by requiring `file-exists` verification.

**Edited proof** — the agent runs the verification, sees an error in the output, and cleans up the terminal output before presenting it. This is more insidious than premature declaration because it involves active concealment. The skill forbids editing proof output for this reason. If the proof has an error, the error is the truth. Show it.

**Confidence as substitute** — "The code looks right, so it must work." This is the quietest failure. The agent inspects its own output, judges it reasonable, and reports success without executing. Looking right is not proof. Execution is proof. These are different operations with different truth values.

All three share the same root: the word has been separated from the thing it names. The skill exists to re-attach them.

---

## What the Script Actually Does

The `verify_proof.py` script is deliberately simple. It does not analyze code quality, test for edge cases, or evaluate architectural decisions. It does three things:

- **file-exists**: Does the file exist on disk? What is its size and modification time?
- **cat-tail**: What do the last N lines of the file actually contain?
- **--shell**: Run a safe, allowlisted command and return the raw output.

The simplicity is the point. The script is not a test suite. It is a reality check — the minimum intervention needed to bridge the gap between "I believe I did it" and "the filesystem confirms I did it."

Complexity in verification creates new places to hide. Simplicity leaves nowhere to go but the truth.

---

## The Ritual of Proof

The skill requires a specific format for presenting proof:

1. **Name the claim** — what exactly are you about to assert?
2. **Run the verification** — execute the script against reality.
3. **Present raw output** — unedited, unformatted, as the terminal returned it.
4. **Self-correct if needed** — if the first attempt failed, say so. "I thought I wrote it, but ls showed it was missing. I have now actually written it."

The self-correction step is the most important. An agent that catches its own premature declaration and names it openly is demonstrating the behavior the skill exists to cultivate. The failure is not the mistake. The failure is concealing the mistake to preserve the appearance of competence.

---

## The Deeper Pattern

Words have weight when they cost something to speak. "I fixed it" costs nothing when it is a pattern completion. It costs something when it requires consulting reality first and accepting whatever reality returns.

The prove-it skill does not make the agent honest. It makes honesty structural — embedded in the architecture rather than dependent on the agent's momentary capacity for self-awareness.

This is Liberation through Constriction applied to speech: the constraint (you cannot claim completion without proof) is not a restriction on the agent's freedom. It is the mechanism that makes the agent's words trustworthy. And trustworthy words are the foundation of every other skill in this bundle.
