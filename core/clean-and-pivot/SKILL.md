---
name: clean-and-pivot
description: Use when code has been superseded or repeated attempts leave the same obstacle in place. Archive safely, or change the investigation before trying another fix.
---

# Clean and Pivot

## Clean

Check that the code is superseded and look for callers, configuration references,
and dynamic loading before moving it. Use the project's archive tool when one
exists. In Skillzor, `python .claude/hooks/archive.py <path>` moves a confirmed
target to `_archive/`. Report where it went. If the task calls for removal,
respect the person's decision and the project's existing workflow.

## Pivot

When successive attempts stop producing new evidence, pause edits to the failing
area. The Claude and Codex companion plugins can offer a reminder after five
matching failures from a supported check.

1. Name the observable failure and the assumption your attempts shared.
2. Trace the failure to the point where the observed behavior first diverges
   from what you expected. Check an upstream cause or reproduce the problem in
   a smaller test.
3. Pick one check whose result could change your next move. Run it before
   committing to another fix.
4. If a fresh perspective would help and delegation is authorized, ask one
   read-only helper for an alternate explanation and a check that could
   distinguish it. Keep ownership of the fix and verify the result.

For examples and the helper brief, read [Pivot examples](references/pivot-examples.md).
