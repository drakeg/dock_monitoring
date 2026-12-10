import tempfile
import unittest
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from store import Store

class StoreTests(unittest.TestCase):
    def test_bootstrap_and_persistence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "portal.db"
            store = Store(path)
            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(lambda _: store.bootstrap("owner", "long-test-password"), range(2)))
            self.assertEqual(sorted(results), [False, True])
            self.assertFalse(store.bootstrap("other", "another-long-password"))
            self.assertTrue(Store(path).authenticate("owner", "long-test-password"))
            self.assertFalse(store.authenticate("owner", "incorrect"))
            profile = json.loads(Path(__file__).with_name("branding.example.json").read_text())
            store.save_branding(profile)
            self.assertEqual(Store(path).load_branding(), profile)
            with self.assertRaises(ValueError):
                store.save_branding({})
            self.assertEqual(store.load_branding(), profile)
