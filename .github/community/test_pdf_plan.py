import importlib.util
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "pdf_plan", Path(__file__).resolve().parents[1] / "pdf_plan.py")
pdf_plan = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pdf_plan)


class RecipePlanTest(unittest.TestCase):
    def plan(self, message, *, official=False, changes=False, rebuild=False):
        def fake_git(*command):
            if command == ("show", "-s", "--format=%B", "after"):
                return message
            if command == ("show", "after:tools/layout/recipes.json"):
                return '{"standard": {}, "large": {}, "compact-print": {}}'
            if command == ("log", "-z", "--format=%B", "before..after"):
                return "rebuild: other change\0" if rebuild else ""
            self.fail(f"Unexpected Git command {command}")

        diff = subprocess.CompletedProcess([], int(changes))
        with (
            patch.object(pdf_plan, "git", side_effect=fake_git),
            patch.object(pdf_plan, "files_at", return_value=["books/demo/manuscript/01.md"]),
            patch.object(pdf_plan.subprocess, "run", return_value=diff),
        ):
            return pdf_plan.plan("before", "after", official)

    def test_release_selects_one_configured_recipe(self):
        for title, recipe in (
            ("release: new edition", "standard"),
            ("release-large: 大字版", "large"),
            ("release-large\n\n说明", "large"),
            ("release-compact-print: test", "compact-print"),
        ):
            with self.subTest(title=title):
                self.assertEqual(self.plan(title, official=True), (["demo"], recipe))

    def test_previews_and_community_builds_use_standard(self):
        self.assertEqual(self.plan("release-large: title"), ([], "standard"))
        self.assertEqual(self.plan("release-large: title", changes=True), (["demo"], "standard"))
        self.assertEqual(self.plan("release-large: title", rebuild=True), (["demo"], "standard"))

    def test_unknown_recipe_fails_instead_of_building_standard(self):
        with self.assertRaisesRegex(ValueError, "Unknown release recipe: missing"):
            self.plan("release-missing: title", official=True)

    def test_other_commit_titles_do_not_release(self):
        for title in ("Release-large: title", "release-notes updates", "docs: release-large"):
            with self.subTest(title=title):
                self.assertEqual(self.plan(title, official=True), ([], "standard"))
