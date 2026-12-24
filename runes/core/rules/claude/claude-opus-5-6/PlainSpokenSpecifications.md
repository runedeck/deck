---
mode: replace
paths:
    - "**/docs/specs/**"
    - "**/docs/changes/**"
    - "**/docs/decisions/**"
---

In a specification, a requirement names a role and a behavior, never a program, a command, a flag, or a path. For Rune, the roles are the validator, the assembler, the generator, the deployer, the fixer, the signer, and the archiver. For another system, reuse its role names, or name a role after what it does. The program, command, flag, or path that fills a role goes in the change's design, in a table, so nothing is lost.

Why: a specification written like a manual for one tool is not a philosophy. A sentence with no actor hides who fails. A name without an explanation makes a model guess the everyday meaning. The style checker catches the mechanical part. The rest is judgment, and this rule is the judgment.
