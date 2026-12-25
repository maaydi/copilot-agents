import tempfile
import unittest
from pathlib import Path

from validate_agents import validate


class ValidateAgentsTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "agents").mkdir()
        self.readme = self.root / "README.md"
        self.readme.write_text("[Reviewer](agents/reviewer.agent.md)\n", encoding="utf-8")

    def write_agent(self, filename: str, header: str) -> None:
        (self.root / "agents" / filename).write_text(
            f"---\n{header}\n---\nReview the requested changes.\n", encoding="utf-8"
        )

    def test_accepts_a_display_name_different_from_the_filename(self) -> None:
        self.write_agent("reviewer.agent.md", "name: Code Reviewer\ndescription: Review code\ntools: [read, search]")
        self.assertEqual(validate(self.root), [])

    def test_accepts_omitted_tools(self) -> None:
        self.write_agent("reviewer.agent.md", "name: Reviewer\ndescription: Review code")
        self.assertEqual(validate(self.root), [])

    def test_rejects_explicit_null_and_empty_tools(self) -> None:
        for value in ("null", "[]"):
            with self.subTest(value=value):
                self.write_agent("reviewer.agent.md", f"name: Reviewer\ndescription: Review code\ntools: {value}")
                self.assertEqual(
                    validate(self.root), ["agents/reviewer.agent.md: tools must be a non-empty list of strings"]
                )

    def test_rejects_duplicate_yaml_keys_and_unsupported_tools(self) -> None:
        self.write_agent("reviewer.agent.md", "name: Reviewer\nname: Other\ndescription: Review code\ntools: [read]")
        self.write_agent("writer.agent.md", "name: Writer\ndescription: Write code\ntools: [editFiles]")
        self.readme.write_text(
            "[Reviewer](agents/reviewer.agent.md)\n[Writer](agents/writer.agent.md)\n", encoding="utf-8"
        )
        self.assertEqual(
            validate(self.root),
            [
                "agents/reviewer.agent.md: duplicate YAML frontmatter keys",
                "agents/writer.agent.md: unsupported Copilot tool aliases: editFiles",
            ],
        )

    def test_reports_duplicate_names_and_stale_catalog_links(self) -> None:
        self.write_agent("reviewer.agent.md", "name: Reviewer\ndescription: Review code\ntools: [read]")
        self.write_agent("writer.agent.md", "name: reviewer\ndescription: Write code\ntools: [edit]")
        self.readme.write_text(
            "[Reviewer](agents/reviewer.agent.md)\n[Writer](agents/old-writer.agent.md)\n", encoding="utf-8"
        )
        self.assertEqual(
            validate(self.root),
            [
                "agents/writer.agent.md: duplicate display name 'reviewer' (also in agents/reviewer.agent.md)",
                "README.md: broken local link: agents/old-writer.agent.md",
                "README.md: missing link to agents/writer.agent.md",
            ],
        )
