"""Tests for the mechanical go-defensive linter."""

import unittest
from pathlib import Path

from tools.lint_go_defensive import lint_source


ROOT = Path(__file__).resolve().parents[1]


def rules(src: str) -> set[str]:
    return {rule for _, rule, _ in lint_source("sample.go", src)}


class LintGoDefensiveTests(unittest.TestCase):
    def test_flags_math_rand_key(self):
        src = 'package p\nimport "math/rand"\nfunc NewKey() string { return string(rune(rand.Int())) }\n'
        self.assertIn("rand-key", rules(src))

    def test_allows_math_rand_without_secret_name(self):
        src = 'package p\nimport "math/rand"\nfunc Roll() int { return rand.Int() }\n'
        self.assertNotIn("rand-key", rules(src))

    def test_flags_panic_in_helper(self):
        src = "package p\nfunc helper() { panic(\"x\") }\n"
        self.assertIn("panic-escape", rules(src))

    def test_allows_panic_in_must_init_and_recover(self):
        src = (
            "package p\n"
            "func init() { panic(\"setup\") }\n"
            "func MustLoad() { panic(\"load\") }\n"
            "func safely() { defer func() { recover() }(); panic(\"work\") }\n"
        )
        self.assertNotIn("panic-escape", rules(src))

    def test_flags_open_without_close(self):
        src = (
            "package p\n"
            "func Read(path string) {\n"
            "  f, err := os.Open(path)\n"
            "  if err != nil { return }\n"
            "  _ = f\n"
            "}\n"
        )
        self.assertIn("open-without-close", rules(src))

    def test_allows_defer_close(self):
        src = (
            "package p\n"
            "func Read(path string) {\n"
            "  f, err := os.Open(path)\n"
            "  if err != nil { return }\n"
            "  defer f.Close()\n"
            "}\n"
        )
        self.assertNotIn("open-without-close", rules(src))

    def test_flags_slice_and_map_alias(self):
        src = (
            "package p\n"
            "func (s *Store) SetTrips(trips []string) { s.trips = trips }\n"
            "func (s *Store) Trips() []string { return s.trips }\n"
            "func (s *Store) SetCounts(counts map[string]int) { s.counts = counts }\n"
            "func (s *Store) Counts() map[string]int { return s.counts }\n"
        )
        found = rules(src)
        self.assertEqual(
            found & {"slice-alias-in", "slice-alias-out", "map-alias-in", "map-alias-out"},
            {"slice-alias-in", "slice-alias-out", "map-alias-in", "map-alias-out"},
        )

    def test_allows_copies(self):
        src = (
            "package p\n"
            "func (s *Store) SetTrips(trips []string) {\n"
            "  s.trips = append([]string(nil), trips...)\n"
            "}\n"
            "func (s *Store) Trips() []string {\n"
            "  out := append([]string(nil), s.trips...)\n"
            "  return out\n"
            "}\n"
        )
        found = rules(src)
        self.assertNotIn("slice-alias-in", found)
        self.assertNotIn("slice-alias-out", found)

    def test_flags_int_instant_and_mutable_global(self):
        src = "package p\ntype Event struct {\n  When int64\n}\nvar defaultKey string\n"
        found = rules(src)
        self.assertIn("int-instant", found)
        self.assertIn("mutable-global", found)

    def test_flags_raw_iota_zero_and_allows_stdout_default(self):
        src = (
            "package p\n"
            "const (\n"
            "  OpAdd Op = iota\n"
            "  OpSub\n"
            ")\n"
            "const (\n"
            "  LogToStdout Dest = iota\n"
            "  LogToFile\n"
            ")\n"
            "const (\n"
            "  OpAdd Op = iota + 1\n"
            "  OpSub\n"
            ")\n"
        )
        found = lint_source("sample.go", src)
        flagged = [rule for line, rule, _ in found if rule == "iota-zero"]
        self.assertEqual(flagged, ["iota-zero"])

    def test_allows_time_and_sentinels(self):
        src = "package p\ntype Event struct {\n  When time.Time\n}\nvar ErrMissing = errors.New(\"missing\")\n"
        found = rules(src)
        self.assertNotIn("int-instant", found)
        self.assertNotIn("mutable-global", found)

    def test_ignores_panic_word_inside_a_string(self):
        src = 'package p\nfunc note() string { return "panic(now)" }\n'
        self.assertNotIn("panic-escape", rules(src))

    def test_fixture_has_the_known_mechanical_bugs(self):
        src = (ROOT / "audit-fixture" / "widget" / "widget.go").read_text(encoding="utf-8")
        found = rules(src)
        self.assertTrue(
            {
                "rand-key",
                "open-without-close",
                "slice-alias-in",
                "slice-alias-out",
                "map-alias-in",
                "map-alias-out",
                "mutable-global",
                "iota-zero",
            }
            <= found
        )


if __name__ == "__main__":
    unittest.main()
