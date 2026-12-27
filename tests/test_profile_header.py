import unittest
import xml.etree.ElementTree as ET


class TestProfileHeader(unittest.TestCase):
    def test_header_identity_and_status(self):
        root = ET.parse("assets/header-steampunk-2027.svg").getroot()
        text = " ".join(
            "".join(element.itertext())
            for element in root.iter()
            if element.tag.endswith("text")
        )

        self.assertEqual(root.attrib["width"], "900")
        self.assertEqual(root.attrib["height"], "320")
        for required in ["Rakibul Hasan", "Rhasan@dev", "2027", "OPEN TO WORK",
                         "Chirirbandar, Dinajpur 5240"]:
            self.assertIn(required, text, required)
        self.assertNotIn("—", text)
        self.assertNotIn("Dhaka BD", text)


if __name__ == "__main__":
    unittest.main()
