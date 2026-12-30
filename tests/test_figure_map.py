"""The map is a consistency check on editorial decisions, never a publication score."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_figure_map import check_map  # noqa: E402

DEMO = ROOT / "examples" / "figure-map"


class FigureMapTest(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.paths = [Path(directory.name) / f"{key}.tsv" for key in ("before", "after", "moves")]
        for p in self.paths:
            p.write_bytes((DEMO / p.name).read_bytes())

    def change(self, index: int, old: str, new: str) -> None:
        path = self.paths[index]
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new), encoding="utf-8")

    def test_many_to_one_and_split_while_preserving_boundary(self) -> None:
        report = check_map(*self.paths)
        self.assertEqual(report["before"]["main"]["totals"]["windows"], 6)
        self.assertEqual(report["after"]["main"]["totals"]["windows"], 2)
        self.assertEqual(report["after"]["supplement"]["totals"]["windows"], 5)
        self.assertEqual(report["after"]["main"]["totals"]["panels"], 3)
        self.assertEqual(report["declared_omissions"], ["F1e"])

    def test_cannot_hide_material_subgroup(self) -> None:
        self.change(2, "F1c S1*", "S1*")
        with self.assertRaisesRegex(ValueError, "keep boundary"):
            check_map(*self.paths)

    def test_no_quota_for_many_repetitions(self) -> None:
        self.change(1, "1 0 1", "1 0 24")
        self.assertEqual(check_map(*self.paths)["after"]["main"]["totals"]["windows"], 25)

    def test_new_extended_unlettered_view(self) -> None:
        with self.paths[1].open("a", encoding="utf-8") as f:
            f.write("E1\t*\t0\tWorked example\n")
        with self.assertRaisesRegex(ValueError, "Unexplained new"):
            check_map(*self.paths)
        with self.paths[2].open("a", encoding="utf-8") as f:
            f.write("+\tE1*\tcheck\tF1\tShow the original input.\n")
        self.assertEqual(check_map(*self.paths)["new_evidence_rows"], 1)

    def test_check_support_cannot_back_a_missing_main(self) -> None:
        self.change(2, "context\tF1", "check\tF9")
        with self.assertRaisesRegex(ValueError, "anchor"):
            check_map(*self.paths)

    def test_every_claim_has_primary_evidence(self) -> None:
        self.change(2, "core", "context")
        with self.assertRaisesRegex(ValueError, "missing core"):
            check_map(*self.paths)

    def test_requested_five_ignores_companion_panels(self) -> None:
        with (
            self.paths[1].open("a", encoding="utf-8") as a,
            self.paths[2].open("a", encoding="utf-8") as moves,
        ):
            for i in range(2, 6):
                a.write(f"F{i}\ta\t1\tSynthetic comparison {i}\n")
                moves.write(f"+\tF{i}a\tcore\tF{i}\tDemonstrate a distinct test\n")
            a.write("E1\ta\t4\tCompanion view\n")
            moves.write("+\tE1a\tcheck\tF5\tInspect subsets\n")
        report = check_map(*self.paths, main_count=5)["after"]
        self.assertEqual(
            [report[x]["figures"] for x in ("main", "extended", "supplement")], [5, 1, 1]
        )
        with self.assertRaisesRegex(ValueError, "through F6"):
            check_map(*self.paths, main_count=6)
        self.change(1, "F2\t", "F7\t")
        with self.assertRaisesRegex(ValueError, "through F5"):
            check_map(*self.paths, main_count=5)

    def test_exact_count_is_opt_in(self) -> None:
        check_map(*self.paths)
        check_map(*self.paths, main_count=1)
        with self.assertRaisesRegex(ValueError, "positive"):
            check_map(*self.paths, main_count=0)

    def test_no_silent_loss(self) -> None:
        self.change(0, "abcde\t1 0 5 0 0", "abcdef\t1 0 5 0 0 1")
        with self.assertRaisesRegex(ValueError, "Missing old panels.*F1f"):
            check_map(*self.paths)

    def test_duplicate_source(self) -> None:
        self.change(2, "F1e\t-", "F1a\t-")
        with self.assertRaisesRegex(ValueError, "repeated source"):
            check_map(*self.paths)

    def test_invalid_destination(self) -> None:
        self.change(2, "F1c S1*", "F1c S2*")
        with self.assertRaisesRegex(ValueError, "destination"):
            check_map(*self.paths)

    def test_incomplete_counts(self) -> None:
        self.change(0, "1 0 5 0 0", "1 0 5")
        with self.assertRaisesRegex(ValueError, "per panel"):
            check_map(*self.paths)


if __name__ == "__main__":
    unittest.main()
