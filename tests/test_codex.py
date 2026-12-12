import json
import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "codex"


def parse_yaml(text):
    # Use the YAML parser bundled with macOS, without pip dependencies.
    result = subprocess.run(
        ["/usr/bin/ruby", "-ryaml", "-rjson", "-e",
         "puts JSON.generate(YAML.safe_load(STDIN.read))"],
        input=text, text=True, capture_output=True, check=True,
    )
    return json.loads(result.stdout)


class CodexTemplates(unittest.TestCase):
    def test_only_portable_defaults(self):
        config = tomllib.loads((ROOT / "config.example.toml").read_text())
        self.assertEqual(set(config), {
            "model", "model_reasoning_effort", "plan_mode_reasoning_effort",
            "agents", "skills",
        })
        self.assertEqual(config["model"], "gpt-6.3-astra")
        self.assertEqual(config["model_reasoning_effort"], "ultra")
        self.assertEqual(config["plan_mode_reasoning_effort"], "ultra")
        self.assertEqual(config["agents"], {
            "default_subagent_model": config["model"],
            "default_subagent_reasoning_effort": config["model_reasoning_effort"],
        })
        self.assertEqual(config["skills"], {"max_context_tokens": 10000})

    def test_roles_inherit_global_defaults(self):
        guide = (ROOT / "AGENTS.md.example").read_text()
        roles = {p.stem: p for p in (ROOT / "agents").glob("*.toml")}
        self.assertEqual(set(roles), {"arquiteto", "construtor", "revisor"})
        for name, path in roles.items():
            with self.subTest(role=name):
                role = tomllib.loads(path.read_text())
                self.assertEqual(set(role), {"name", "description", "developer_instructions"})
                self.assertEqual(role["name"], name)
                self.assertTrue(all(value.strip() for value in role.values()))
                self.assertIn(f"`{name}`", guide)

    def test_explicit_mcp(self):
        skill = ROOT / "skills" / "context7-mcp"
        opening, metadata, body = (skill / "SKILL.md").read_text().split("---", 2)
        self.assertEqual(opening, "")
        self.assertTrue(body.strip())
        self.assertEqual(parse_yaml(metadata)["name"], "context7-mcp")
        config = parse_yaml((skill / "agents/openai.yaml").read_text())
        self.assertIs(config["policy"]["allow_implicit_invocation"], False)
