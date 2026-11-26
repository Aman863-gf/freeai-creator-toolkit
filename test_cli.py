import unittest
from freeai_creator_toolkit.cli import build_brief, slugify


class ToolkitTests(unittest.TestCase):
    def test_build_brief_includes_idea(self):
        brief = build_brief("Learn Python")
        self.assertIn("# Content Brief: Learn Python", brief)
        self.assertIn("Research questions", brief)

    def test_empty_idea_rejected(self):
        with self.assertRaises(ValueError):
            build_brief("  ")

    def test_slugify(self):
        self.assertEqual(slugify("Hello, AI World!"), "hello-ai-world")


if __name__ == "__main__":
    unittest.main()
