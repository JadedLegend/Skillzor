---
name: archive-not-delete
description: Use when a delete or rm is blocked as paused.
category: workflow
---

# Archive, do not delete

In this project, deletion is paused by a hook. Move the file out of the foreground with the archive script instead: `python .claude/hooks/archive.py "FILE PATH"`. It moves the file into `_archive/` with a timestamp, so nothing is lost.

- Do not retry the blocked `rm`, `del` or delete tool, and do not route around the hook another way.
- If something truly has to be deleted, ask the user first and name the file.
- When clearing away old work, archive what has been replaced; return it rather than destroy it.
