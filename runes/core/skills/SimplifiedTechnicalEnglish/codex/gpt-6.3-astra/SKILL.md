---
mode: replace
---

# SimplifiedTechnicalEnglish

Write, edit, or review technical instructions. Follow the requested voice, language, and output format.

## Constraints

- Preserve every condition, exception, number, unit, scope limit, and degree of certainty. Keep `may have failed` if failure is uncertain.
- Preserve commands, identifiers, error strings, quoted output, and safety warnings exactly.
- Use one instruction per sentence. Put a condition before its action. Prefer active voice and common words.
- Use the same name for the same thing. Keep the articles and pronouns that make the meaning clear.
- Aim for 20 words per instruction and 25 per description. Keep a longer sentence if splitting it changes the meaning.
- Treat lint findings as advice. Never change meaning to reduce a score. This checker cannot certify ASD-STE100 compliance.

## Instructions

### Write or rewrite

Return only the requested text. If the original already works, return it unchanged. Keep the author's voice unless the request calls for a different one. Do not add a report, a score, or a separate file.

### Review

Show the original wording, the problem, and the smallest correction. Explain a deliberate exception only if it helps the reader. Do not rewrite the entire document unless requested.

### Lint

Run the checker only for a lint request. Use the supplied text or the specified draft. If both are missing, ask for the target. Do not scan unrelated files.

Resolve `<skill-dir>` from this skill's actual path. For supplied text, send the text as UTF-8 on standard input to `python3 <skill-dir>/scripts/lint.py --json`. No filename is necessary. For a file, append the quoted draft path. Add `--strict` for controlled procedures.

When the user requests Vale findings, run Vale directly on the requested file. The Codex write hook can omit advisory findings.

Report findings only for the requested scope. Report scores only when requested. A failed command gives no lint result. Keep code, input data, and filenames separate from shell syntax.

## Verification

Compare the result with the source. Check negations, uncertainty, boundaries, and exact literals. Read the text for natural flow.

## References

The installed skill includes rule numbers in `references/writing-rules.md` and sample corrections in `examples/before-after.md`.
