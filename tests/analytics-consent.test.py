from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class AnalyticsConsentTests(unittest.TestCase):
    def test_no_html_page_loads_google_tag_manager_before_consent(self):
        pages = list(ROOT.rglob("*.html"))
        self.assertTrue(pages, "Expected repository HTML pages")
        for page in pages:
            content = page.read_text(encoding="utf-8")
            with self.subTest(page=str(page.relative_to(ROOT))):
                self.assertNotIn("googletagmanager.com/gtm.js", content)
                self.assertNotIn("GTM-N7RBHG8K", content)

    def test_shared_consent_manager_defaults_denied_and_loads_only_after_opt_in(self):
        source = (ROOT / "analytics-consent.js").read_text(encoding="utf-8")
        self.assertIn('window.gtag("consent", "default", denied)', source)
        self.assertIn("choice.analytics === true", source)
        self.assertIn('script.src = "https://www.googletagmanager.com/gtm.js?id="', source)
        self.assertIn('containerId = "GTM-N7RBHG8K"', source)
        self.assertIn('event.detail.analytics === true', source)
        self.assertIn('textContent = "Privacy choices"', source)
        self.assertIn("localStorage.removeItem(consentKey)", source)
        self.assertIn('analytics_storage: "denied"', source)

if __name__ == "__main__":
    unittest.main()
