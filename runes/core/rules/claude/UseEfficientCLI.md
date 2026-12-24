---
mode: append
---

Claude Code is the exception to the rule about manual prefixes. Write the `rtk` prefix yourself, even though the hook is active. The hook changes an unprefixed command after auto mode reviewed it. Auto mode then refuses that call, and it can refuse the other calls in the same response. The hook leaves a command that already has the prefix unchanged.

In Claude Code, write `rtk git -C repo status` instead of `cd repo && rtk git status`. The shell guard asks you to split the joined form.
