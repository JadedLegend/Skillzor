---
name: advisor
description: Use when the user explicitly asks for Advisor to build, brainstorm, review, or consult another model in Codex. Astra directs the task and uses a low, medium, or high subagent budget.
---

# Advisor

Run Advisor when the user selects this skill or explicitly asks to use it. This
invocation requests delegation when it helps the task, within the chosen cap and
ordinary host permissions. Keep the primary chat in charge. Start in an Astra
chat when possible. If the primary model is known to be different, tell the user
which model is directing this run and continue with the requested workflow.
The skill cannot change the chat's model.

## Choose the work and budget

Infer build, brainstorm, or review from the request. A one-time consult is a
focused brainstorm. Use medium when no level is named.

| Level | Total new helpers | Build | Brainstorm | Review |
| --- | --- | --- | --- | --- |
| Low | 1 | Luna implements a bounded change. Astra checks it. | Terra or Sol explores one open question. | Luna checks behavior or Sol checks a design risk. |
| Medium | 3 | One Terra or Sol consult when useful, Luna implements, and an independent reviewer checks the result. | Terra and Sol bring separate perspectives. A third helper can investigate a material disagreement. | Luna and Sol inspect separate risks. A third helper can verify a disputed finding. |
| High | 5 | Terra and Sol can advise, Luna implements, then fresh Luna and Sol can review. | Start with up to two perspectives. Use later slots for questions their findings raise. | Start with Luna and Sol. Use later slots for distinct risks or findings that warrant another check. |

Caps count all newly created helpers across the whole task, including fresh
instances of the same model. Use zero when direct work suffices. Preserve the
count if the task changes phase. The user can change levels, including lowering
the cap below the current total. In that case, use zero additional slots. At
the cap, continue directly or identify the specific decision that remains open.

## Make the handoff count

Ask Terra for a different reading of user intent or the experience in use, or
Sol for a technical tradeoff or a discriminating check. Ask for a recommendation,
its decisive assumption, and what evidence would change it. Consult early if
an ambiguous decision would change the build, or after attempts at the same
failure stop producing evidence.

Ask Luna to code only when the brief can name the expected behavior, owned
files, and a check. Review in fresh sessions. Luna examines observable behavior
and edge cases. Sol examines interactions and regressions in surrounding code.
Reviewers return concrete findings with evidence and keep the working tree
read-only. Astra inspects the actual result and runs the relevant check.

Use the native subagent tool and choose a supported model explicitly. When the
tool takes `model` and `fork_turns`, request `fork_turns: "none"` with the
model override. Current known slugs are `gpt-6.1-terra`, `gpt-6.2-sol`, and
`gpt-6-luna`. Prefer the matching variants listed by the current host. If a
model is unavailable, name the gap and use another supported model only when it
fits the requested role. If delegation is unavailable, do the available work
directly and report that. Never claim a helper was consulted without a result.

Each brief carries the relevant user intent, the question or deliverable, the
evidence and previous attempts, and the expected result. Give helpers only
context they need. Tell all helpers to leave delegation to Astra. Tell workers
they share the workspace, to preserve others' changes, and to edit only the
files they own. Parallelize independent read-only work and keep writers on
disjoint files. Wait for the results you need. Explain what changed in Astra's
decision and what still needs checking.

## Keep the count and optional reminder

On Windows, use the bundled script at `scripts/advisor.ps1` relative to this
skill's installed directory. Call it by absolute path with PowerShell. It
uses the current Codex thread ID and stores only the mode, level, slots and
reminder expiry in the system temporary directory. Serialize script mutations.

- Start or update the current task with `-Action Configure -Mode build|brainstorm|review -Level low|medium|high`. Pass only the fields the user wants changed for a continuing task. The first configure defaults to medium and requires a mode.
- Use `-Action Status` before resuming an ongoing task. For a clearly new task after an abandoned one, finish the abandoned run first.
- Use `-Action Reserve` before each new launch. It returns a slot ID. Spawn
  only after it succeeds. If the tool confirms it created no agent, return
  that slot with `-Action Release -Slot <slot-id>`. Keep the slot when the
  launch outcome is unknown. An existing helper's follow-up uses no new slot.
- Pass `-Reminder on` to Configure only when requested. The reminder lasts
  until task completion, explicit off, or 24 hours from opt-in. To turn it off,
  configure with `-Reminder off`. The plugin's trusted compaction hook sends
  one model-facing line with the current count. In Desktop, enable the bundled
  hook via Review hooks or Settings > Hooks if prompted.
- Use `-Action Finish` on completion or explicit cancellation. Keep state
  during an unfinished task awaiting user input.

If the script or chat ID is unavailable, keep the count in the primary chat
and say that the reminder is unavailable. If a continuing task's count is
unclear, reconstruct it from available evidence before any additional spawn.
The ledger limits reservations made through the skill. Host tools and
permissions still govern actual launches.

Report the level, helpers used, material contributions, and Astra's check
briefly when handing back the result.
