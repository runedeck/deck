"""Check portable skill sources and their rendered provider bundles.

Set RUNE_TEST_BINARY to the candidate Rune executable. These checks use
temporary modules. They do not deploy skills or invoke a model.
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "runes/core/skills"
NAMES = (
    "AdoptArtifact",
    "BenchArtifact",
    "BuildAvatar",
    "BuildSkill",
    "SimplifiedTechnicalEnglish",
)
CLAUDE_SCOPED = ("AdoptArtifact", "BenchArtifact", "SimplifiedTechnicalEnglish")


def body(text):
    return text.split("\n---\n", 1)[1].strip()


def field(text, key):
    header = text.split("\n---\n", 1)[0]
    match = re.search(rf"^{re.escape(key)}: (.*)$", header, re.MULTILINE)
    return match.group(1) if match else None


def content_paths(root):
    return {
        path.relative_to(root)
        for path in root.rglob("*")
        if path.is_file()
        and ".provenance" not in path.relative_to(root).parts
        and path.relative_to(root).parts[0] not in {"claude", "codex"}
    }


class PortableSkillContentTests(unittest.TestCase):
    def test_all_existing_source_subject_digests_match_their_content(self):
        for name in NAMES:
            for sidecar in (SKILLS / name).rglob(".provenance/*.yaml"):
                source = sidecar.parent.parent / sidecar.name.removesuffix(".yaml")
                if not source.is_file():
                    continue
                with self.subTest(source=source.relative_to(ROOT)):
                    statement = sidecar.read_text()
                    subject = statement.split("subject:", 1)[1].split("\npredicate:", 1)[0]
                    expected = re.search(r"sha256: ([0-9a-f]{64})", subject).group(1)
                    self.assertEqual(hashlib.sha256(source.read_bytes()).hexdigest(), expected)


class PortableSkillAssemblyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        binary = os.environ.get("RUNE_TEST_BINARY")
        if not binary:
            raise AssertionError("Set RUNE_TEST_BINARY for the required candidate checks")
        cls.binary = str(Path(binary).resolve())
        if not Path(cls.binary).is_file():
            raise AssertionError(f"Candidate Rune executable is missing: {cls.binary}")

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix="portable-skills-")
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.source = self.directory / "source"
        self.source.mkdir()
        (self.source / "module.yaml").write_text("name: fixture\nversion: 0.1.0\n")
        (self.source / "config.yaml").write_text(
            "providers:\n"
            "    claude:\n        enabled: true\n"
            "    codex:\n        enabled: true\n"
            "    gemini:\n        enabled: false\n"
            "    opencode:\n        enabled: false\n"
            "    agentskills:\n        enabled: false\n"
        )
        for name in NAMES:
            shutil.copytree(
                SKILLS / name,
                self.source / "skills" / name,
                symlinks=True,
                ignore=shutil.ignore_patterns(".provenance", "__pycache__"),
            )

    def run_rune(self, *arguments):
        return subprocess.run(
            [self.binary, *arguments, "--source", str(self.source)],
            cwd=self.directory,
            text=True,
            capture_output=True,
            timeout=60,
            check=False,
        )

    def test_all_five_skills_pass_source_layers(self):
        result = self.run_rune("validate", "--skill-layers", "--json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["valid"])
        self.assertGreaterEqual(report["checked"], len(NAMES))
        self.assertEqual(report["findings"], [])

    def test_claude_scopes_preserve_procedures_and_do_not_enter_codex(self):
        result = self.run_rune("assemble")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        rendered = {}
        for name in CLAUDE_SCOPED:
            expected = field((SKILLS / name / "claude/SKILL.md").read_text(), "allowed-tools")
            self.assertTrue(expected, name)
            for provider in ("claude", "codex"):
                with self.subTest(skill=name, provider=provider):
                    text = (self.source / "build" / provider / "skills" / name / "SKILL.md").read_text()
                    rendered[(name, provider)] = text
                    self.assertEqual(field(text, "allowed-tools"), expected if provider == "claude" else None)
                    self.assertIsNone(field(text, "mode"))
        claude_adopt = (self.source / "build/claude/skills/AdoptArtifact/SKILL.md").read_text()
        self.assertEqual(
            field(claude_adopt, "argument-hint"),
            field((SKILLS / "AdoptArtifact/claude/SKILL.md").read_text(), "argument-hint"),
        )
        for name in CLAUDE_SCOPED:
            (self.source / "skills" / name / "claude/SKILL.md").unlink()
        result = self.run_rune("assemble")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for (name, provider), text in rendered.items():
            with self.subTest(baseline=name, provider=provider):
                baseline = (self.source / "build" / provider / "skills" / name / "SKILL.md").read_text()
                self.assertEqual(body(text), body(baseline))

    def test_astra_rules_and_skill_are_scoped_to_the_selected_model(self):
        model = "gpt-6.3-astra"
        rules = ROOT / "runes/core/rules"
        variants = rules / "codex" / model
        shutil.copytree(rules, self.source / "rules", ignore=shutil.ignore_patterns(model))

        def assemble(*args):
            result = self.run_rune("assemble", *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            rendered = {}
            for provider in ("codex", "claude"):
                root = self.source / "build" / provider
                rendered[provider] = {
                    path.name: path.read_text().strip() for path in (root / "rules").glob("*.md")
                }
                rendered[provider]["skill"] = (root / "skills/SimplifiedTechnicalEnglish/SKILL.md").read_text()
            return rendered

        default = assemble()
        shutil.copytree(variants, self.source / "rules/codex" / model)
        self.assertEqual(assemble(), default)
        self.assertEqual(assemble("--model", "gpt-5.5"), default)
        selected = assemble("--model", model)
        self.assertEqual(selected["claude"], default["claude"])
        for variant in sorted(variants.glob("*.md")):
            with self.subTest(rule=variant.name):
                expected = body(variant.read_text())
                self.assertEqual(selected["codex"][variant.name], expected)
                self.assertNotIn(expected, default["codex"][variant.name])
                self.assertTrue(default["codex"][variant.name])

        rule = "UseSimplifiedTechnicalEnglish.md"
        markdown = body((rules / "codex" / rule).read_text())
        self.assertEqual(default["claude"][rule], (rules / rule).read_text().strip())
        self.assertIn((rules / rule).read_text().strip(), default["codex"][rule])
        for result in (default, selected):
            self.assertEqual(result["codex"][rule].count(markdown), 1)
        original, astra = default["codex"]["skill"], selected["codex"]["skill"]
        for key in ("name", "description"):
            self.assertEqual(field(astra, key).strip('"'), field(original, key).strip('"'))
        variant = body((SKILLS / "SimplifiedTechnicalEnglish/codex" / model / "SKILL.md").read_text())
        variant = re.sub(r"\A# .*\n+", "", variant)
        self.assertIn(variant, body(astra))
        self.assertNotIn(variant, body(original))

    def test_claude_rules_reach_only_the_selected_model(self):
        origin, rules = ROOT / "runes/core/rules", self.source / "rules"
        # The fixture adds a model with its own rules, so the check covers each
        # kind even when the deck has none: other text, a rule without a base,
        # and a rule that only names the files it applies to.
        fixture, other = "claude-with-variant", "claude-without-variant"
        own = {
            "OnePurpose.md": "---\nmode: replace\n---\n\nOther text for one model.\n",
            "OnlyHere.md": "---\nmode: replace\n---\n\nA rule for one model.\n",
            "SkillLayout.md": '---\nmode: append\npaths:\n    - "**/skills/**"\n---\n',
        }
        models = [path.name for path in (origin / "claude").glob("*") if path.is_dir()]
        names = {*own, *(path.name for path in (origin / "claude").rglob("*.md"))}
        for layer in ("", "claude", "codex", *(f"claude/{model}" for model in models)):
            for name in names:
                if (origin / layer / name).is_file():
                    target = rules / layer / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(origin / layer / name, target)
        (rules / "claude" / fixture).mkdir(parents=True)
        for name, text in own.items():
            (rules / "claude" / fixture / name).write_text(text)
        models.append(fixture)
        # The fixture carries its own registry and asks for the `paths` field,
        # so the check does not depend on the defaults of the candidate executable.
        registry = {"claude": ["claude-opus-4-6", other, *models], "codex": ["gpt-5.5"]}
        (self.source / "config").mkdir()
        (self.source / "config/models.yaml").write_text(json.dumps(registry))
        config = self.source / "config.yaml"
        enabled = "    claude:\n        enabled: true\n"
        self.assertIn(enabled, config.read_text())
        config.write_text(config.read_text().replace(enabled, enabled + "        keep_fields:\n            rules: [paths]\n"))

        def read(path):
            # A rule can exist for one model only. Other bundles then lack the file.
            return path.read_text() if path.is_file() else ""

        def assemble(*args):
            result = self.run_rune("assemble", *args)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            return {
                provider: {name: read(self.source / "build" / provider / "rules" / name) for name in names}
                for provider in ("claude", "codex")
            }

        def limits(text):
            block = re.search(r"\A---\n(?:.*\n)*?paths:\n((?:[ \t]*- .*\n)+)", text)
            return re.findall(r"- [\"']?(.*?)[\"']?$", block.group(1), re.MULTILINE) if block else []

        default = assemble()
        self.assertEqual(assemble("--model", other), default)
        for model in models:
            selected = assemble("--model", model)
            self.assertEqual(selected["codex"], default["codex"])
            for name in names:
                with self.subTest(model=model, rule=name):
                    variant, rendered = rules / "claude" / model / name, selected["claude"][name]
                    if not variant.is_file():
                        self.assertEqual(rendered, default["claude"][name])
                        continue
                    text, base = variant.read_text(), read(rules / name).strip()
                    self.assertTrue(body(text) or limits(text))
                    self.assertIn(body(text), rendered)
                    self.assertEqual(limits(rendered), limits(text))
                    self.assertNotEqual(rendered, default["claude"][name])
                    if base:
                        self.assertEqual(base in rendered, field(text, "mode") != "replace")

    def test_both_providers_receive_every_shared_companion(self):
        result = self.run_rune("assemble")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for name in NAMES:
            source = self.source / "skills" / name
            for provider in ("claude", "codex"):
                with self.subTest(skill=name, provider=provider):
                    bundle = self.source / "build" / provider / "skills" / name
                    self.assertEqual(content_paths(bundle), content_paths(source))
                    self.assertFalse((bundle / "claude").exists())
                    self.assertFalse((bundle / "codex").exists())
                    for path in content_paths(source):
                        if path.parts[0] in {"scripts", "assets", "config"}:
                            self.assertEqual((bundle / path).read_bytes(), (source / path).read_bytes())

    def test_shared_reference_cannot_reintroduce_quoted_native_syntax(self):
        path = self.source / "skills/BuildSkill/ClaudeSkill.md"
        with path.open("a") as handle:
            handle.write("\nA forbidden quoted example: `AskUserQuestion`.\n")
        result = self.run_rune("validate", "--skill-layers", "--json")
        self.assertNotEqual(result.returncode, 0)
        report = json.loads(result.stdout)
        self.assertFalse(report["valid"])
        self.assertTrue(any(
            finding["code"] == "CSI007_HARNESS_LEAKAGE"
            and Path(finding["path"]).resolve() == path.resolve()
            and finding.get("token") == "AskUserQuestion"
            for finding in report["findings"]
        ), report["findings"])


if __name__ == "__main__":
    unittest.main()
