"""Unit tests for atlas.py pure-Python sync, placement, and drift checks."""

import json
import sys
import unittest
from pathlib import Path

ATLAS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ATLAS_DIR))
import atlas


class AtlasMaintenanceTest(unittest.TestCase):
    def test_drift_passes_on_current_tree(self):
        self.assertEqual(atlas.check_drift(), 0)

    def test_clean_headline_strips_markdown_and_tex(self):
        raw = r"Minimum price in $m\,2^{O(r\log(r+1))}$ ops for `Sym⁵` with [proof](foo.pdf)"
        cleaned = atlas.clean_headline(raw)
        self.assertNotIn("$", cleaned)
        self.assertNotIn("`", cleaned)
        self.assertNotIn("foo.pdf", cleaned)
        self.assertTrue(cleaned.endswith("."))

    def test_auto_place_site_finds_valid_inland_point_for_every_area(self):
        area_list, by_code, by_heading = atlas.load_areas()
        cat = atlas.parse_catalogue(by_heading)
        sites, _ = atlas.load_sites()
        for cfg in area_list:
            code = cfg["code"]
            if code == "E":
                continue
            pt = atlas.auto_place_site("synthetic_test_paper", cfg, sites, cat["mermaid_edges"])
            x, y = pt
            poly = atlas.ISLAND_SEEDS[cfg["island"]]
            self.assertTrue(atlas.point_in_poly(x, y, poly), f"{code}: {pt} outside polygon")
            self.assertGreaterEqual(atlas.dist_to_poly_edges(x, y, poly), 20.0, f"{code}: {pt} too close to shore")
            for k, (_a, _n, ox, oy, _s) in sites.items():
                self.assertGreaterEqual(
                    ((x - ox) ** 2 + (y - oy) ** 2) ** 0.5,
                    38.0,
                    f"{code}: {pt} too close to {k} ({ox}, {oy})",
                )

    def test_web_assets_match_data_js(self):
        docs = atlas.pub / "docs"
        raw = (docs / "data.js").read_text()
        meta = json.loads(raw.split("const atlas = ", 1)[1].rstrip().rstrip(";"))
        self.assertIn("keySprite", meta)
        self.assertEqual(set(meta["papers"]), set(atlas.load_sites()[0]))
        for view in list(meta["links"]) + ["world", "key"]:
            self.assertTrue((docs / "art" / f"{view}.png").is_file(), f"missing art/{view}.png")
        # No orphan PNGs in docs/art/.
        expected_pngs = {f"{v}.png" for v in list(meta["links"]) + ["world", "key"]}
        actual_pngs = {p.name for p in (docs / "art").glob("*.png")}
        self.assertEqual(actual_pngs, expected_pngs)


if __name__ == "__main__":
    unittest.main()
