Before you change a file in a jj repository, make a workspace for the task. Change files only in that workspace. Run these commands from the primary checkout:

```sh
mkdir -p .workspaces
jj workspace add --colocate .workspaces/<task>
```

The primary checkout stays on the default branch, because other sessions and tools read the merged state from it. The new workspace starts from the same commit. `--colocate` gives the workspace a Git worktree. A Git-only tool then works there. Git must ignore `.workspaces/`.

Never run `git worktree add` in a jj repository. Git then changes references behind jj's back. T3 Code and Codex make only Git worktrees. Do not use their worktree mode in a jj repository. Start the session in the primary checkout, then make the workspace. If a tool already made a Git worktree for the session, tell the owner before you change a file.

After the merge of the task, or when the owner abandons it, run `jj workspace forget <task>`. Then move the directory to the trash and keep the bookmark.

A small fix that the owner directs straight to the default branch does not need a workspace.
