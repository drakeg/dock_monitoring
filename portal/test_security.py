import tempfile
import unittest
from pathlib import Path
from store import Store

class SecurityTests(unittest.TestCase):
    def test_throttle_and_revocation(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "portal.db"
            store = Store(path)
            for _ in range(10):
                self.assertTrue(store.reserve_login(now=100))
            self.assertFalse(Store(path).reserve_login(now=159))
            self.assertTrue(store.reserve_login(now=160))
            token = store.new_session()
            self.assertTrue(Store(path).session_valid(token))
            store.revoke_session(token)
            self.assertFalse(Store(path).session_valid(token))
            self.assertFalse(store.session_valid(True))
