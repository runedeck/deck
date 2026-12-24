---
mode: replace
---

Name the directory in the command itself. Use the tool's own flag, such as `git -C <path>` or `jj -R <path>`, or give absolute paths. Do not start a command with `cd <path> &&`: the shell guard asks you to split it. Use that form only for a tool that reads its configuration from the current directory, such as cargo. The shell working directory does not follow your focus, so a relative path can reach the wrong tree.

Before a mutating command in a repository with several worktrees, confirm the target: `git -C <path> rev-parse --show-toplevel`. Never run a state change from an assumed working directory.
