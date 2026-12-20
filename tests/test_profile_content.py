import unittest
from pathlib import Path


class TestProfileContent(unittest.TestCase):
    def test_cv_backed_profile_content(self):
        text = Path("README.md").read_text(encoding="utf-8")

        for required in [
            "Rakibul Hasan", "Rhasan@dev", "2027", "remote",
            "Apr, 2023 - Mar, 2024", "13 Oct, 2025 - 30 Mar, 2026",
            "Apr, 2023 - Present", "CODERSOFT", "ClippingBD",
            "United International University", "OllamoMUI",
            "https://rhasan-dev-bd-com.vercel.app/",
            "https://ollamomui.vercel.app/",
            "https://grad-bridge-beta.vercel.app/",
            "https://github.com/Rhasan2026",
            "<!-- STATS:START -->", "<!-- STATS:END -->",
        ]:
            self.assertIn(required, text, required)

        for forbidden in [
            "1.5 yrs", "—", "4213504162", "A13785782",
            "MD Helal Sarkar", "Mrs. Ruckshana Pervin", "14 Nov, 2000", "A+",
            "facebook.com", "@bscse.uiu.ac.bd", "JQWH+7F2",
            "full-time or contract", "rbkhan007",
        ]:
            self.assertNotIn(forbidden, text, forbidden)

    def test_old_username_absent_from_all_tracked_files(self):
        files = [
            "README.md",
            "assets/header.svg",
            "assets/footer.svg",
            ".github/workflows/update-readme.yml",
            ".github/workflows/snake.yml",
        ]
        for name in files:
            text = Path(name).read_text(encoding="utf-8")
            self.assertNotIn("rbkhan007", text, name)


if __name__ == "__main__":
    unittest.main()
