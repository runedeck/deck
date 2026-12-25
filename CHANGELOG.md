# Changelog

All notable changes to Rune Deck are documented here, following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Add the NoTautologicalTests rule in core, selected from the `prose` cast: write a test only when a defect in the behavior can make it fail.
- Add writing and report rules for Fable 5.2: plain English by default, STE on request, and its own CiteSources, NoAgenticAttribution, NoItemCounts, and WriteConciseReports rules.
- Add writing rules for Opus 5.6: plain English by default, STE on request, and its own CaptureOnTouch, Deslop, PlainSpokenLanguage, PlainSpokenSpecifications, and ReportFailures rules.
- Add shell rules for Opus 5.6: write the `rtk` prefix, give the directory in the command, and send one command per call.
- Add the UseTaskWorkspaces rule in core: each task in a jj repository gets a colocated workspace under `.workspaces/`, and VersionControl names the same command.
- Add the `provisioning` module shell: `PROVISION_ROOT` defaults, the `all` cast leaves it out, no executable file in it, and a two-model comparison record per rune (provisioning-joins-the-deck).
- Add the BrowserbaseToolkit skill in development: read a blocked page through a Browserbase cloud browser as clean markdown (automate-cloud-browsers-browserbase).
- Add `scripts/eval-rune` and `evals/`: each case runs with the rune and without it, and each run leaves a record and an optional GIF (runes-carry-eval-records).
- Add eval suites with records for twelve core and development runes, listed in `evals/` (runes-carry-eval-records).
- Add the FullSend skill in development: take one task to a merge-ready pull request while the owner reads nothing, then ask once, through the question tool, to merge.
- Add the PruneTests skill in development: delete tests that no plausible bug can fail, repair weak ones with a recorded mutation, and hand the pull request to FullSend.
- Add the AskBeforeMovingData and AnswerBeforeEditing rules in core.
- Add the Dotfiles Scanner and Online Mentions routines with a deterministic detector the run takes from the deck object store, and retire GitHub Exposure (scanner-routines-from-deck).
- Add `routines/`: the Repository Digest and Weekly Ceremony Audit prompts as deck files a Claude Code routine reads at `main`, with the instance values in the provider stub (routine-prompts-from-deck).
- Add `scripts/check-ontology`: the smoke fixture names each finding in `ontology/smoke/expected.tsv`, and the graph check prints each violation by node. Both hooks call it.
- Add `supersedes`, `archived`, and `status` to the record vocabulary, a JSON-LD context for every frontmatter key, and shapes for supersession and status (decision-records-match-template).
- Add `scripts/check-decision-shape`: a sign on each consequence, a harness on each consulted model, and a resolvable `upstream` or `related` entry (decision-records-match-template).
- Add the PreferTrash rule in core: delete with `trash`, never with `rm`. On macOS the script moves items to the Trash that Finder shows and empties. Build directories go with `rm` first.
- Add the DetachedJob skill in development: start a long command in its own session so no tool timeout, terminal close, or session exit stops it, then wait for its exit code and read its log.
- Add recorded proofs for record-proof-per-scenario, playable-proof-recordings-page, and convenient-proof-page-viewer under `docs/proofs/`, and DECK-0019 from the archived cast-player decision.
- AcceptanceTesting hands over a proof as a page: `scripts/proof-page.py` builds it from the casts with the html-tools player, and the GIF alone is an unfinished handover (convenient-proof-page-viewer).
- Map the ontology terms to the upstream corpus, trial each part alone with a recorded verdict, and take no dependency on a pre-1.0 implementation (modeled-information-format-alignment).
- Adopt five open-source tools for the review funnel and keep custom code for the ceremony only (DECK-0011).
- Add the Links workflow, which fetches every external URL one time each week and leaves the commit path offline.
- Add the Core Vale style rule for a named citation (CORE-0009).
- Add the Core Vale style rule for the word directory (CORE-0004).
- Add the Core Vale style rule that requires MUST in a specification, an error that runs on specification files only (CORE-0019).
- Add the writing and conduct rules in core: CiteSources, LessIsMore, NoEmDash, NoItemCounts, NoAgenticAttribution, AsciiDiagrams, ScenarioTitles, OnePurpose, and AvoidDuplication.
- Select the writing and conduct rules from the `prose`, `authoring`, and `delivery` casts.
- Add the change layout, testable requirements, one canonical tree, three-word names, archive as acceptance, and owner review of each rule before archive (lifecycle-of-a-change, CORE-0019).
- Add records CORE-0001 to CORE-0009 and CORE-0018 for the first principles (plain-text-first-principles).
- Add four capabilities that make the first principles checkable: plain-text-is-futureproof, markdown-with-yaml-frontmatter, instructions-stay-vendor-neutral, and lint-enforced-foundation-requirements.
- Add records CORE-0010 to CORE-0012 for the decision record format (keep-architecture-decision-records).
- Add two checks that fail on a shared record id and on a one-sided link between a change and its record (keep-architecture-decision-records).
- Add a bare name and an `x-rune-` long form to each record field, and run the decisions schema on every record.
- Add four casts, `core`, `authoring`, `delivery`, and `prose`, so a consumer selects a cast in `.rune` instead of listing paths.
- Add the AcceptanceTesting skill in core: one recorded scene for each scenario, an expectation on every THEN, and the GIF and transcript filed as behavior proof (DECK-0015).
- Fail a recording when an expectation fails (DECK-0015).
- Add the ContinuousIntegration skill in core: run the commit and push check stages locally with every tool required, and record each stage exit status before a push or a signature (DECK-0013).
- Add the AgenticOntology skill in core: admit a term before prose uses it, name an artifact from its lifecycle stage, audit for synonyms, and retire a term by deprecation (DECK-0014).
- Add `rune:Proof` to the ontology as prove-stage evidence, with its shape (DECK-0014).
- Add five micro-rules in core: CaptureOnTouch, FixAtTheHighestLeverage, ReportFailures, FlagRuleConflicts, and OwnersVoice.
- Add the VerifyClaims and Deslop rules in core: evidence before assertion, and slop stripped at write time.
- Add the idea-to-merge flywheel design with records DECK-0008 and DECK-0009 (agentic-first-pipeline-rules).
- Add the intake-ideas-with-pushback, extract-lessons-from-reviews, and agents-propose-checks-decide capabilities and the IntakeIdea skill (agentic-first-pipeline-rules).
- Add the VersionControl BabysitPR companion, which runs review pipelines, repairs bot findings, and repeats until the head is merge-ready.
- Add the check-provenance hook: a rune or sidecar edit fails when its provenance subject digest is stale, and `--fix` repairs it.
- Restore bench.py in BenchArtifact as one config-driven driver for the quick, snapshot, plan, run, grade, judge, and report steps.
- Add the AnchorWorkingDirectory rule in core: each shell command chain starts from an absolute path.
- Add `ontology/rune.ttl`, which names the deck kinds with established vocabularies (DECK-0010).
- Add `ontology/shapes.ttl`, which states the first three axioms as SHACL shapes (DECK-0010).
- Add six guarded prek hooks: rumdl, typos, Vale with the STE and Deslop styles, lychee offline, actionlint, and zizmor. Each hook skips when its binary is absent.
- Add a prek hook that proves the ontology parses.
- Add a prek hook that validates changed spec directories with the openspec CLI.
- Add a repo-local dcg tool policy that redirects grep to rg and find to fd and blocks casual secret reads.
- Add repo-local dcg guardrails that block bare git push and shell writes into `.provenance/`.
- Add the backlog at `docs/todos/todo.txt` in the todo.txt format.
- Add an output-token column to benchmark tables with the corpus mean for the baseline run and for the artifact run, and the delta.
- Add the initial scaffold.
- Add the BenchArtifact skill to benchmark any skill, rule, or agent against a baseline across models, with per-model aggregation and a self-contained report (DECK-0001).
- Add the ReviewMarkers rule in core through the block-review ceremony.
- Add the UseSimplifiedTechnicalEnglish rule in core: all prose follows ASD-STE100, with a bad and good example pair.
- Add the SimplifiedTechnicalEnglish skill in core from two merged upstreams: the STE rule set, the 39 recurring errors, worked examples, measured samples, and the ste-lint checker.
- Add the VersionControl skill in core: commit and staging discipline, push policy, history rewrites, branch cleanup, worktrees, jj colocated flow, and hardware-key signing.
- Add the VersionControl platform governance companions, `GitHub.md` for `gh` and `GitLab.md` for `glab`.
- Add the `ste` skill, a short Claude command for `SimplifiedTechnicalEnglish` that stays hidden from model invocation.
- Add the RTK skill in core: prefix shell commands with the rtk proxy for 60 to 90 percent output-token savings.
- Add the UseEfficientCLI rule in core: search selectively with fd, rg, ast-grep, and gh --json field selection.
- Add the BuildTask skill, which prepares provider tasks.
- Add the ConfigureScanners skill with four prompt-only public exposure scanners for Claude and ChatGPT.

### Changed

- Change RemoteWrites, BabysitPR, ForgeCycle, MergeTrain, and FullSend for a review without seals: the session marks its draft ready after a clean verdict, and the owner's key signs release tags only.
- Sync the ceremony files to skeleton `2c8fb6c0` through `copier update`: no `owner-seal` check, no signature check on a direct push to `main`, and fixtures out of the prose hooks.
- Sync the ceremony files to skeleton `d7c9bdf7` through `copier update`: Quality on push and merge queue, `scripts/trash`, `secretspec.toml` with the CI secrets and its hook, GPT display names.
- Change BuildSkill's trigger-eval scripts and review page to a clean-room rewrite with tests, so the deck carries no copied skill-creator code.
- Give Astra 6.3 its own core rules for shell commands, approvals and reporting. Keep measurements and requested wording intact.
- Change the Dotfiles Scanner to read acknowledgements from `.auditignore.yaml` and to run the detector from a checked copy in the scratch directory (scanner-routines-from-deck).
- Routine notifications open with the result and whether to act, group details in bullets, end with one next step, and show health only when degraded (routine-prompts-from-deck).
- Require `### Consequences` under `## Decision Outcome` with `[+]` and `[-]` items, as the runeADR template states, and convert every record (decision-records-match-template).
- Restore the source dates and the provenance of CORE-0001, correct the section order in CORE-0011, and repair two `related` entries that named records that do not exist.
- Fix the guarded push: the root checkout is refused by workspace identity (the old template test passed a dirty root), and a head that does not descend from the remote bookmark is refused.
- RemoteWrites: the session offers a remote pull request or branch write and no longer refuses it. It lists the commands and asks "Do you want me to do this on your behalf?" A yes covers them once.
- Sync the ceremony files to skeleton `6374d8fc` through `copier update`: seven dcg packs with fixtures, `.dcg.toml`, the reviewer label table, the direct-push signature check, admin-role rulesets.
- Write the Purpose of the `playable-proof-recordings-page` and `convenient-proof-page-viewer` specifications in place of the archive stub.
- Change the correctness caller to skeleton `5e4657bf`: the controller runs on every same-repository push, draft or ready, so the green draft starts the review round.
- Change the ceremony files to skeleton `60ad8249` through `copier update`: owner-seal and verify-seal messages and nonce, jq guards, versioned display names, `thread-resolver.yaml` retired.
- Allow the owner to direct a small fix straight to the default branch in VersionControl.
- Require the full prek check set locally with `REQUIRE_GATES=1` and a fast-forward guarded push for a direct fix.
- Change the `all` cast to select every rune. It selected only `meta/**` before.
- Change every specification and delta to use MUST.
- Split commits-carry-model-identity out of model-identity-on-commits so each capability stays under 150 lines.
- Change VersionControl so the primary checkout stays on the default branch and each work branch gets a worktree.
- Document a landing checklist and a supersession check for dirty worktrees in VersionControl.
- Change VersionControl so a jj colocated repository uses jj workspaces and the repository jj push alias.
- Refuse a generation footer, tool badge, or session link in commit messages and pull request bodies (VersionControl).
- Rename the spec waiver label from `spec:none` to `ignore:spec`, matching the `ignore:` family every runedeck repository uses.
- Change AdoptArtifact to keep block verdicts in temporary CLI sessions and commit only source-level provenance sidecars (DECK-0002).
- Change the authorship check to read separate author and trailer lists from `authors.yaml`, so a trailer attribution no longer validates an author field.
- Move the BuildSkill evaluation step to BenchArtifact, with the loop, agent templates, review viewer, and evaluation schemas.
- Change the core skill schema to accept `targets`, `disable-model-invocation`, and `user-invocable`.
- Change the SafetyFirst contract test to run the portable discovery procedure, so it no longer needs a Claude Code variant.

### Removed

- Remove the BenchArtifact eval viewer, which no instruction used and which carried copied skill-creator code.
- Remove the Claude Code variant of SafetyFirst. Its load-time probe stopped the skill from loading where Bash was not granted, and the canon alone scores 0.44 against 0 (runes-carry-eval-records).
- Remove the legacy per-block review ledgers from BuildSkill and ReviewMarkers.
- Remove the dated markdown backlog.

### Fixed

- Fix core skill steps that fail as written: the ContinuousIntegration log recipe, the lint step for supplied text, a pull request step in IntakeIdea, and names of missing skills.
- Fix the fallback term checker to report an italic or a bold term that the file links elsewhere. Only a run-in label such as `**Change ceremony.**` stays plain.
- Fix the ReviewChange term links to point at the glossary pages by repository URL, so the bundle passes the source-layer check and the links survive deployment (skill-term-links-survive-deployment).
- Fix VersionControl's directory advice: `gh -R` and `glab -R` take a remote `OWNER/REPO`, so a local directory needs its own `cd` call (runes-carry-eval-records).
- Fix the Dotfiles Scanner to fetch the whole branch history and report a scan that stops at a shallow boundary as incomplete (scanner-routines-from-deck).
- Fix a Dotfiles notification bullet to point to the first file before a commit message (scanner-routines-from-deck).
- Fix the Repository Digest and Weekly Ceremony Audit to end with the notification text only (routine-prompts-from-deck).
- Fix every routine to send the final message text as the notification, with a listed headline (routine-prompts-from-deck).
- Fix the Weekly Ceremony Audit to deepen the deck and skeleton checkouts before it classifies a difference (routine-prompts-from-deck).
- Fix the AcceptanceTesting proof page: declare UTF-8, wrap a line longer than the screen, and keep the screen at the recorded height so the controls do not move during playback.
- Fix the identity tests to expect the versioned display names the synced `author-identity.py` derives (`Claude Fable 5.2`, not `Claude`).
- Fix the decision record shape to accept every uppercase family. It allowed DECK and RUNE only, so all nineteen CORE records failed on the real graph.
- Add a hook that validates the real graph on every ontology, record, or rule commit.
- Fix the RTK guidance to preserve standard-input payloads through passthrough or file arguments.
- Fix the meta module to include its required empty defaults file.
- Fix stable shell to validate the `rune` skill with the shared meta skill schema.
- Fix the skill hook to validate each entrypoint against its nearest `.mdschema`.
- Fix the UseEfficientCLI rule to match the command guard: write an overwrite redirect to a literal path, and send output through `tee` when the path needs a variable.
