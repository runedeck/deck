---
mode: replace
---

When RTK is available, prefix external commands with `rtk` unless a hook already does it. Leave shell builtins, assignments, redirections and operators to the shell. RTK runs binaries directly and skips aliases.

For `gh` requests that read a body from standard input, use `rtk proxy gh` or a file argument. The `rtk gh` filter can discard the body even when the command succeeds.

Use `rg` for text, `fd` for paths, `jq` for JSON, `yq` for YAML and `mlr` for tables in CSV or TSV. Request only the fields you need. Use an available file-reading tool or a bounded shell read. Never parse structured data with line filters.

Keep `noclobber` and command guards enabled. Check the destination before any overwrite. Use `>>` to append. If a guard refuses a redirect, check the permitted operation and destination. Do not retry the refused form. See the RTK skill for command-specific guidance.
