import re
import unittest
from pathlib import Path


def slugify(heading):
    # Matches GitHub's heading anchor slugger closely enough for this README.
    slug = heading.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    return re.sub(r"\s", "-", slug)


class TestRankingContent(unittest.TestCase):
    def setUp(self):
        self.text = Path("README.md").read_text(encoding="utf-8")

    def test_breadcrumb_anchors_match_headings(self):
        headings = re.findall(r"^#{2,3} (.+)$", self.text, flags=re.M)
        slugs = {slugify(h) for h in headings}
        anchors = re.findall(r"\[.*?\]\((#[a-z0-9-]+)\)", self.text)
        self.assertTrue(anchors, "expected breadcrumb anchor links")
        for anchor in anchors:
            self.assertIn(anchor[1:], slugs, anchor)

    def test_no_invisible_seo_markup(self):
        # GitHub strips <meta>/<script> from READMEs; the JSON-LD used to
        # render as visible raw text on the profile.
        self.assertNotIn("<script", self.text)
        self.assertNotIn("<meta ", self.text)
        self.assertNotIn("application/ld+json", self.text)

    def test_local_and_global_sections_linked(self):
        for needle in [
            "https://rhasan.codernesthq.online/solutions/nextjs-development-agency",
            "https://rhasan.codernesthq.online/solutions/rag-pipeline-development",
            "https://rhasan.codernesthq.online/solutions/rust-api-development-services",
            "https://rhasan.codernesthq.online/solutions/threejs-3d-web-development",
            "rhasan.codernesthq.online/free-tools",
        ]:
            self.assertIn(needle, self.text, needle)

    def test_referenced_assets_exist(self):
        for ref in sorted(set(re.findall(r"assets/[A-Za-z0-9._-]+", self.text))):
            self.assertTrue(Path(ref).exists(), ref)

    def test_architecture_uses_mermaid(self):
        self.assertIn("```mermaid", self.text)
        self.assertIn("flowchart", self.text)

    def test_stats_svg_has_no_false_github_metrics(self):
        stats = Path("assets/github-stats.svg").read_text(encoding="utf-8")
        for forbidden in ["160+", "Day Streak", "Repositories"]:
            self.assertNotIn(forbidden, stats, forbidden)
        for required in ["20+", "Production Apps", "26+", "AI Models Integrated",
                         "+$490", "Fixed-Price Builds", "60", "Day Free Maintenance"]:
            self.assertIn(required, stats, required)

    def test_ranking_playbook_present(self):
        doc = Path("docs/ranking/chirirbandar-global-seo-playbook.md")
        self.assertTrue(doc.exists())
        text = doc.read_text(encoding="utf-8")
        for required in [
            "Chirirbandar, Dinajpur 5240", "Ranirbandar", "Bing Places",
            "Apple Maps", "Do you offer in-person", "RhasanStudio (Rhasan@dev)",
        ]:
            self.assertIn(required, text, required)

    def test_repo_map_present(self):
        doc = Path("docs/repo-map.md")
        self.assertTrue(doc.exists())
        text = doc.read_text(encoding="utf-8")
        for required in [
            "README.md",
            "assets/header-steampunk-2027.svg",
            "scripts/update-readme-stats.mjs",
            "docs/ranking/chirirbandar-global-seo-playbook.md",
        ]:
            self.assertIn(required, text, required)

    def test_tests_run_in_ci(self):
        workflow = Path(".github/workflows/tests.yml")
        self.assertTrue(workflow.exists())
        self.assertIn("unittest discover", workflow.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
