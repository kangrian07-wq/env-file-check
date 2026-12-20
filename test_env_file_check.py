import unittest
from env_file_check import parse_env, check

EXAMPLE = "DATABASE_URL=\nAPI_KEY=\nDEBUG=false\n"
ENV = "DATABASE_URL=postgres://secret-host/db\nDEBUG=\nEXTRA_KEY=surprise\nEXTRA_KEY=again\n"

class TestEnvCheck(unittest.TestCase):
    def test_parse_handles_quotes_comments_export(self):
        values, dupes = parse_env('export A="hello world"\n# comment\nB=2 # inline\n')
        self.assertEqual(values, {"A": "hello world", "B": "2"})
        self.assertEqual(dupes, [])
    def test_check_categories(self):
        result = check(EXAMPLE, ENV)
        self.assertEqual(result["missing"], ["API_KEY"])
        self.assertEqual(result["empty"], ["DEBUG"])
        self.assertEqual(result["extra"], ["EXTRA_KEY"])
        self.assertEqual(result["duplicates"], ["EXTRA_KEY"])
    def test_clean_env_has_no_problems(self):
        result = check(EXAMPLE, "DATABASE_URL=x\nAPI_KEY=y\nDEBUG=true\n")
        self.assertTrue(all(not v for v in result.values()))

if __name__ == "__main__":
    unittest.main()
