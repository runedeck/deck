---
mode: replace
---

Set the working directory on each shell call. If the tool cannot set it, use an absolute path with `cd`.

Before a write, confirm the intended checkout with `jj root` in a jj workspace or `git rev-parse --show-toplevel` in a Git worktree. A different checkout can contain the same relative path.
