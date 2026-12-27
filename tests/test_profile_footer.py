import unittest
import xml.etree.ElementTree as ET


class TestProfileFooter(unittest.TestCase):
    def test_footer_identity(self):
        root = ET.parse("assets/footer.svg").getroot()
        text = " ".join(
            "".join(element.itertext())
            for element in root.iter()
            if element.tag.endswith("text")
        )

        self.assertEqual(root.attrib["width"], "900")
        self.assertEqual(root.attrib["height"], "120")
        for required in [
            "Rakibul Hasan",
            "Rhasan@dev",
            "Fixed-price Next.js, AI/RAG and studio services, from Chirirbandar to worldwide.",
            "Chirirbandar, Dinajpur 5240",
        ]:
            self.assertIn(required, text, required)
        self.assertNotIn("—", text)
        self.assertNotIn("Dhaka BD", text)
        self.assertNotIn('"', text)


if __name__ == "__main__":
    unittest.main()
