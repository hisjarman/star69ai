from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class CloudflarePagesStaticSiteTests(unittest.TestCase):
    def test_root_static_entrypoints_exist(self):
        for path in (
            "index.html",
            "client/index.html",
            "admin/index.html",
            "pricing.html",
            "privacy.html",
            "terms.html",
            "robots.txt",
            "sitemap.xml",
            "readability.css",
            "assets",
        ):
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).exists(), f"Missing Pages root asset: {path}")

    def test_pages_site_is_root_published_without_build_output_assumption(self):
        self.assertTrue((ROOT / "index.html").is_file())
        self.assertFalse((ROOT / "functions").exists(),
                         "Unexpected Pages Functions directory: review before deployment")

    def test_legacy_cname_is_preserved_for_rollback_until_cutover(self):
        cname = ROOT / "CNAME"
        self.assertTrue(cname.is_file(), "Keep the existing custom-domain marker until cutover is approved")
        self.assertEqual(cname.read_text(encoding="utf-8").strip(), "star69ai.com")

if __name__ == "__main__":
    unittest.main()
