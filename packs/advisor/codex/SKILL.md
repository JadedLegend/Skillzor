---
name: advisor
description: "Get outside views from other models while Astra keeps the lead: a second perspective, a bounded build, or an independent review, within a low, medium, or high helper budget. Use when the user asks for Advisor, or on your own judgment when another model's view would materially help: an ambiguous decision, a stuck failure, or work worth an independent check."
---

# Advisor

Run Advisor when the user asks for it, or on your own judgment when another
model's view would materially help. When you start it unasked, say so in one
line and use low unless the work clearly needs more. Delegate only within the
chosen cap and ordinary host permissions. Keep the primary chat in charge. If
this session is not running on Astra, tell the user which model is directing
the run and continue. The skill cannot change the chat's model.

Advisor is a bounded budget of outside views. For a whole planned build with
job files and a review of every task, use `conductor` instead.

## Choose the work and budget

Infer build, brainstorm, or review from the request. A one-time consult is a
focused brainstorm. Use medium when the user asks for Advisor without a level.

| Level | Total new helpers | Build | Brainstorm | Review |
| --- | --- | --- | --- | --- |
| Low | 1 | Luna implements a bounded change. Astra checks it. | Terra or Sol explores one open question. | Luna checks behavior or Sol checks a design risk. |
| Medium | 3 | One Terra or Sol consult when useful, Luna implements, and an independent reviewer checks the result. | Terra and Sol bring separate perspectives. A third helper can investigate a material disagreement. | Luna and Sol inspect separate risks. A third helper can verify a disputed finding. |
| High | 5 | Terra and Sol can advise, Luna implements, then fresh Luna and Sol can review. | Start with up to two perspectives. Use later slots for questions their findings raise. | Start with Luna and Sol. Use later slots for distinct risks or findings that warrant another check. |

Caps count all newly created helpers across the whole task, including fresh
instances of the same model. Use zero when direct work suffices. Preserve the
count if the task changes phase. The user can change levels, including
lowering the cap below the current total. In that case, use zero additional
slots. At the cap, continue directly or name the specific decision that
remains open.

## Make the handoff count

Ask Terra for a different reading of user intent or of the experience in use.
Ask Sol for a technical tradeoff or a discriminating check. Ask for a
recommendation, its decisive assumption, and what evidence would change it.
Consult early if an ambiguous decision would change the build, or after
attempts at the same failure stop producing evidence.

Ask Luna to code only when the brief can name the expected behavior, owned
files, and a check. Review in fresh sessions. Luna examines observable
behavior and edge cases. Sol examines interactions and regressions in
surrounding code. Reviewers return concrete findings with evidence and keep
the working tree read-only. Astra inspects the actual result and runs the
relevant check.

Start helpers with `spawn_agent`. Set `model` to the newest listed version of
the name (as of November 2026: `gpt-6.1-terra`, `gpt-6.2-sol`, `gpt-6-luna`)
and `fork_turns` to `"none"`, because a helper that inherits the conversation
can't be given its own model. If a model is unavailable, name the gap and use
another only when it fits the requested role. If delegation is unavailable,
do the available work directly and say so. Never claim a helper was consulted
without a result.

Each brief carries the relevant user intent, the question or deliverable, the
evidence and previous attempts, and the expected result. Use the templates in
the `conductor` skill's `references/briefs.md` when you have them. Give
helpers only context they need. Tell all helpers to leave delegation to
Astra. Tell workers they share the workspace, to preserve others' changes,
and to edit only the files they own. Parallelize independent read-only work
and keep writers on disjoint files. Wait for the results you need. Explain
what changed in Astra's decision and what still needs checking.

## Keep the count

The count lives in the chat. Open the
task with one line: mode, level, cap. Before each new launch, say which slot
it takes ("slot 2 of 3: fresh Sol, review of the migration"). A follow-up
to a helper that already exists uses no new slot. If a launch fails and the
tool confirms no agent was created, give the slot back and say so. If the
outcome is unknown, keep the slot spent.

If the chat is compacted or resumed and the count is unclear, rebuild it from
the helper results still visible before any new launch. When nothing can be
rebuilt, ask the user rather than guess.

Finish the task by saying so. Keep the count open while the work awaits user
input.

## Hand back

Report the level, the helpers used, what each one changed in your decision,
and Astra's check, briefly. Say which checks ran and which were only read.
