"""Reconcile the compressed public sample, paired locators and printed role table."""

import csv
import re
import unittest
from collections import Counter
from pathlib import Path
from statistics import median, quantiles
from urllib.parse import urlsplit

REF = Path(__file__).resolve().parents[1] / "references"


class PlacementSampleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        with (REF / "placement-sample.tsv").open(encoding="utf-8-sig", newline="") as f:
            cls.rows = list(csv.DictReader(f, delimiter="\t"))
        cls.guide = (REF / "placement-sample.md").read_text(encoding="utf-8")

    def test_article_counts_and_imaging_comparison(self) -> None:
        nbme = [r for r in self.rows if r["journal"] == "Nature Biomedical Engineering"]
        for subset, expected in [(self.rows, [1, 4, 7, 12, 2, 1]), (nbme, [0, 3, 1, 4, 2, 1])]:
            counts = [len(r["main_pages"].split()) for r in subset]
            self.assertEqual([counts.count(n) for n in range(3, 9)], expected)
            self.assertEqual(median(counts), 6)
        studies = {
            "CellSAM",
            "Cellpose 2.0",
            "Cellpose3",
            "μSAM",
            "Omnipose",
            "HistoPlexer",
            "VirtualMultiplexer",
            "ROSIE",
        }
        rows = [r for r in self.rows if r["paper"] in studies]
        self.assertEqual(len(rows), 8)
        data = []
        for r in rows:
            for groups, plots, windows in zip(
                r["groups"].split(), r["plots"].split(), r["windows"].split(), strict=True
            ):
                n = 0 if plots == "-" else len(plots.split(","))
                axes = 0 if windows == "-" else sum(map(int, windows.split(",")))
                data.append((int(groups), n, axes))
        selected = [v for v in data if v[2] > 0]
        self.assertEqual((len(data), len(selected)), (43, 31))
        self.assertEqual([median(x) for x in zip(*data, strict=True)], [3, 1, 2])
        self.assertEqual(
            [quantiles(x, method="inclusive") for x in zip(*selected, strict=True)],
            [[3, 4, 5], [1, 2, 3], [2, 3, 6]],
        )

    def test_locator_matches_article_and_companion(self) -> None:
        self.assertEqual(len(self.rows), len({r["doi"] for r in self.rows}))
        for r in self.rows:
            with self.subTest(paper=r["paper"]):
                doi = r["doi"].rsplit("/", 1)[-1]
                first = int(r["main_example"][1:])
                other = int(r["support_example"][1:])
                self.assertTrue(1 <= first <= len(r["main_roles"]))
                self.assertGreater(other, 0)
                root = f"https://www.nature.com/articles/{doi}"
                self.assertEqual(r["main_link"], f"{root}/figures/{first}")
                if r["support_example"].startswith("E"):
                    self.assertLessEqual(other, len(r["ed_pages"].replace("-", "").split()))
                    link = f'{root}#Fig{len(r["main_roles"]) + other}'
                else:
                    self.assertEqual(
                        urlsplit(r["supplement_pdf"]).netloc, "static-content.springer.com"
                    )
                    page = r["supplement_caption_pages"].split()[other - 1]
                    link = f'{r["supplement_pdf"]}#page={page}'
                self.assertEqual(r["support_link"], link)
                for k in ("doi", "main_link", "support_link"):
                    self.assertIn(f"]({r[k]})", self.guide)

    def test_counts_are_per_numbered_figure(self) -> None:
        for r in self.rows:
            with self.subTest(paper=r["paper"]):
                for locators, roles in [
                    ("main_pages", "main_roles"),
                    ("ed_pages", "extended_roles"),
                    ("supplement_caption_pages", "supplement_roles"),
                ]:
                    pages = r[locators].replace("-", "").split()
                    self.assertEqual(len(pages), len(r[roles].replace("-", "")))
                    self.assertTrue(all(int(p) > 0 for p in pages))
                figures = zip(
                    r["first"],
                    r["groups"].split(),
                    r["plots"].split(),
                    r["windows"].split(),
                    r["main_roles"],
                    strict=True,
                )
                for lead, size, kinds, counts, _ in figures:
                    labels = [] if kinds == "-" else kinds.split(",")
                    axes = [] if counts == "-" else counts.split(",")
                    self.assertEqual(len(labels), len(axes))
                    self.assertLessEqual(len(axes), int(size))
                    self.assertEqual(lead == "Q", kinds[0] in "az")
                    self.assertTrue(all(int(k) > 0 for k in axes))

    def test_table_recomputed_from_article_codes(self) -> None:
        totals = []
        for field in ("main_roles", "extended_roles", "supplement_roles"):
            result = Counter("".join(r[field].replace("-", "") for r in self.rows))
            self.assertEqual(set(result), set("MBOVXR"))
            totals.append(result)
        printed = re.findall(r"^\| ([MBOVXR]) [^|]+\| (\d+) \| (\d+) \| (\d+) \|", self.guide, re.M)
        self.assertEqual({r[0] for r in printed}, set("MBOVXR"))
        for role, *columns in printed:
            self.assertEqual([int(v) for v in columns], [t[role] for t in totals])


if __name__ == "__main__":
    unittest.main()
