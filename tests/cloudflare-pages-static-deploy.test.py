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


    def test_mission_control_navigation_billing_copy_and_layout_contract(self):
        client_html = (ROOT / "client/index.html").read_text(encoding="utf-8")
        client_js = (ROOT / "client/client.js").read_text(encoding="utf-8")
        client_css = (ROOT / "client/mission-control-command-refit.css").read_text(encoding="utf-8")
        home_html = (ROOT / "index.html").read_text(encoding="utf-8")

        self.assertNotIn('class="client-home-tab"', client_html,
                         "The redundant top-header Mission Control button must stay removed")
        self.assertEqual(client_html.count('class="client-nav-item client-nav-home"'), 1,
                         "Keep exactly one sidebar Mission Control home control")
        self.assertIn('data-page="overview"', client_html)
        self.assertIn('id="preview-dashboard"', client_html)
        self.assertIn('id="preview-app"', client_html)
        self.assertIn('data-preview-page="billing"', client_html)
        self.assertIn('document.querySelectorAll("[data-preview-page]")', client_js)
        self.assertIn(".client-preview-shell", client_css)
        self.assertIn("cc-billing-metrics{display:grid", client_css)
        self.assertIn('id="cc-billing-gate-notice"', client_html)
        self.assertIn("Billing activation is not complete", client_html)
        self.assertIn("ACTIVATION PENDING", client_js)
        self.assertIn("STATUS CHECK FAILED", client_js)
        self.assertIn("Billing status could not be loaded", client_js)
        self.assertIn('id="cc-bundle-purchase"', client_html)
        self.assertIn('id="cc-auto-topup-panel"', client_html)
        self.assertIn(".cc-consent-list label.cc-consent-option", client_css)
        self.assertIn(":has(input:checked)", client_css)
        self.assertIn("aria-live=\"polite\"", client_html)
        self.assertIn('document.querySelectorAll("[data-page]")', client_js)
        self.assertIn('src="/assets/main_logo.webp"', client_html)
        self.assertIn('src="/assets/main_logo.webp"', (ROOT / "site-header.js").read_text(encoding="utf-8"))
        self.assertIn('assets/main_logo.webp', home_html)
        self.assertNotIn("No automatic overages or surprise usage charges", client_html)
        self.assertIn("aspect-ratio:4/5", client_css)
        self.assertIn("#auth{", client_css)
        self.assertIn("overflow-wrap:anywhere", client_css)

    def test_legacy_cname_is_preserved_for_rollback_until_cutover(self):
        cname = ROOT / "CNAME"
        self.assertTrue(cname.is_file(), "Keep the existing custom-domain marker until cutover is approved")
        self.assertEqual(cname.read_text(encoding="utf-8").strip(), "star69ai.com")

if __name__ == "__main__":
    unittest.main()
