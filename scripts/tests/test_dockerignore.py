import unittest
from pathlib import Path


class DockerignoreTests(unittest.TestCase):
    def test_dockerignore_excludes_local_rebuild_state_from_build_context(self):
        dockerignore = (Path(__file__).resolve().parents[2] / ".dockerignore").read_text(encoding="utf-8")

        self.assertIn(".worktrees", dockerignore)
        self.assertIn("data", dockerignore)
        self.assertIn("data-prod", dockerignore)
        self.assertIn("logs", dockerignore)
        self.assertIn("scripts/.runtime", dockerignore)

    def test_builder_excludes_environment_and_local_databases(self):
        root = Path(__file__).resolve().parents[2]
        rules = (root / ".dockerignore").read_text(encoding="utf-8").splitlines()
        for pattern in ("**/.env", "**/.env.*", "**/*.db", "**/*.db-*",
                        "**/*.sqlite", "**/*.sqlite-*", "**/*.sqlite3", "**/*.sqlite3-*"):
            with self.subTest(pattern=pattern):
                self.assertIn(pattern, rules)
        for build in ("web/default/dist", "web/classic/dist"):
            self.assertNotIn(build, rules)


if __name__ == "__main__":
    unittest.main()
