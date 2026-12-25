# Portable Skill Authoring Specification

## Purpose

A shared skill states what to do in capability terms, so every harness can run it. Native tool names and scopes stay in that harness's metadata variant, an author proves compliance with the source-layer check before claiming it, and skill creation runs through the repeatable artifact loop. DECK-0018 records the decision.

## Requirements

### Requirement: Shared instructions use portable capabilities

Generic skill entrypoints and shared companions MUST avoid foreign harness literals forbidden by the source-layer policy.
They MUST prescribe a portable fallback when a required capability is unavailable.

#### Scenario: A structured question tool is unavailable

- **WHEN** the harness has no structured question tool
- **THEN** the workflow uses its prescribed plain-text fallback
- **AND** it preserves the question content and required evidence

### Requirement: Native tool scopes remain in their harness layer

Claude tool scopes MUST live in explicit Claude variants.
A metadata-only variant MUST use an additive mode and preserve the complete base procedure.

#### Scenario: A Claude metadata variant is selected

- **WHEN** assembly selects the metadata-only Claude variant
- **THEN** its native scope metadata is retained for Claude
- **AND** the portable base procedure remains intact
- **AND** the Codex bundle contains no Claude invocation literals

### Requirement: Interview capacity follows the available tool

BuildAvatar MUST retain its 20-to-30-question interview scope.
Each structured round MUST respect the available tool's actual capacity.

#### Scenario: The harness accepts fewer questions per call

- **WHEN** the tool's question capacity is below the previous round size
- **THEN** the workflow uses additional rounds
- **AND** it preserves the complete interview scope

### Requirement: Authoring compliance requires the layer gate

The authoring procedure MUST require the source-layer lint for each new or changed skill.
It MUST distinguish schema validation, rendered compatibility, and native acceptance.

#### Scenario: A new skill contains a forbidden native call

- **WHEN** the layer gate reports the forbidden call
- **THEN** the author cannot declare the skill compliant
- **AND** the report identifies the source path and finding

### Requirement: Shared rules agree with variant resolution

SkillLayout and ArtifactLength MUST describe model variants under the owning provider and exact configured model ID.
A provider or model entrypoint MUST NOT count as a second canonical skill.
UseEfficientCLI MUST prescribe the available file-reading capability without requiring a particular harness tool name.

#### Scenario: An author adds guidance for one model

- **WHEN** the author follows the shared rules to add model-specific guidance
- **THEN** the variant uses `<provider>/<exact-model-id>/SKILL.md`
- **AND** the canonical identity remains unchanged

### Requirement: Codex rules follow the selected model

The portability check MUST compare the default Codex and Astra core rules and prose skill and verify that the Claude instructions stay unchanged.

#### Scenario: An author selects Astra for core rules

- **WHEN** an author assembles core rules for `gpt-6.3-astra`
- **THEN** each selected replacement reaches Codex in place of its shared rule
- **AND** selecting no model or a different Codex model keeps the shared behavior
- **AND** the selection leaves Claude instructions unchanged

#### Scenario: An author selects Astra for Codex prose

- **WHEN** assembly selects `gpt-6.3-astra` for Codex
- **THEN** the prose rule defaults to natural English and reserves STE for explicit requests and controlled procedures
- **AND** the skill keeps its canonical name and description
- **AND** other Codex models keep the base STE procedure
- **AND** all Codex models keep progress notes in chat unless a maintained record is required or requested
- **AND** the Claude rule and skill instructions stay unchanged

### Requirement: Claude rules follow the selected model

The portability check MUST verify that a rule variant for one Claude model enters the bundle only when assembly selects that model.
It MUST verify that the Codex bundle never contains Claude text.
It MUST verify that a Claude rule keeps the list of files that it applies to when the configuration keeps that list.

#### Scenario: Assembly selects a Claude model with its own rule

- **WHEN** assembly selects a Claude model that has its own version of a rule
- **THEN** the Claude bundle contains that version
- **AND** a Claude model without its own version keeps the base rule
- **AND** a rule that exists for one model only stays out of every other bundle

#### Scenario: Claude rule applies to some files only

- **WHEN** a rule for one Claude model names the files that it applies to
- **THEN** the Claude bundle for that model contains the base text and that list of files
- **AND** every other bundle contains the base text without the list

### Requirement: Skill implementation uses the repeatable artifact loop

BuildSkill creation and validation MUST route through one implementation-loop companion.
The procedure MUST freeze requirements, worker scope, independent reviewer roles, and expected checks.
It MUST require executable evidence and return material failures to implementation or contract review.
It MUST keep missing native evidence and approval status separate from local check success.

#### Scenario: A worker reports success without current evidence

- **WHEN** the required receipt is absent, stale, or bound to another candidate
- **THEN** the author cannot declare the implementation verified
- **AND** the procedure repeats the required checks against the current candidate

### Requirement: The portability check tests behavior

The portability check MUST run the assembler, the validator, or a helper, and compare the result with the source files.
It MUST NOT assert that a source file contains a given sentence.
It MUST NOT hold a digest of a source file.

#### Scenario: Author rewords a rule

- **WHEN** an author changes the wording of a rule or a skill and keeps its behavior
- **THEN** the portability check passes without an edit of a test
- **AND** a change that breaks assembly or validation still fails the check
