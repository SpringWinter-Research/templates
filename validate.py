"""Check standalone distribution contracts without loading app code or databases."""
from pathlib import Path
import json
import unittest
from package import release_files

ROOT = Path(__file__).resolve().parent
TEMPLATES = ("nextjs-postgres", "react-fastapi", "node-postgres", "rails-postgres", "worker-valkey")

class DistributionTest(unittest.TestCase):
    def test_public_export_has_only_reviewed_sources(self):
        files = release_files()
        paths = [str(path.relative_to(ROOT)) for path in files]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertFalse(any("node_modules" in path or "/.venv/" in path for path in paths))
        self.assertTrue(all(not path.endswith("/.env") for path in paths))
        self.assertTrue(all(path.is_relative_to(ROOT) for path in files))

    def test_independent_template_contracts(self):
        for name in TEMPLATES:
            root = ROOT / name
            for required in ("README.md", "AGENTS.md", "CLAUDE.md", ".env.example", ".gitignore", ".dockerignore"):
                self.assertTrue((root / required).is_file(), f"{name}/{required}")
            self.assertIn("approval", (root / "AGENTS.md").read_text())
            self.assertIn("SpringWinter", (root / "README.md").read_text())
            if (root / "package.json").exists():
                package = json.loads((root / "package.json").read_text())
                lock = json.loads((root / "package-lock.json").read_text())
                self.assertEqual(package["dependencies"], lock["packages"][""]["dependencies"])
            if (root / "pyproject.toml").exists(): self.assertTrue((root / "uv.lock").is_file())
        self.assertTrue((ROOT / "rails-postgres/Gemfile.lock").is_file())
        self.assertTrue((ROOT / "react-fastapi/backend/uv.lock").is_file())

if __name__ == "__main__": unittest.main()
