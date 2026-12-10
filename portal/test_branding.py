import json
import unittest
from pathlib import Path
from branding import validate

class BrandingTests(unittest.TestCase):
    def setUp(self):
        self.profile = json.loads(Path(__file__).with_name("branding.example.json").read_text())

    def test_valid(self):
        self.assertEqual(validate(self.profile), self.profile)

    def test_invalid(self):
        for key, value in [("companyName", ""), ("productName", "x"*101), ("primaryColor", "red;"), ("accentColor", None), ("supportEmail", "bad\naddress")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(dict(self.profile, **{key: value}))

    def test_unknown(self):
        with self.assertRaises(ValueError):
            validate(dict(self.profile, admin=True))

if __name__ == "__main__":
    unittest.main()
