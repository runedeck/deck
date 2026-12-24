---
mode: append
---

## Claude Code

Claude Code is the exception to the advice about manual prefixes. Its auto mode refuses a command that a hook changed after the review, so write the `rtk` prefix yourself.

Write `rtk git -C repo status` instead of `cd repo && rtk git status`. The shell guard asks you to split the joined form.
