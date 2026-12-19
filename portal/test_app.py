import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from app import create_app
from store import Store

class PortalTests(unittest.TestCase):
    @patch('app.snapshot', return_value=dict(targets=5, healthy=4, backup_enabled=1, backup_success=1, backup_age=60))
    def test_login_branding_logout(self, mock_snapshot):
        with tempfile.TemporaryDirectory() as directory:
            db = Path(directory) / "portal.db"
            Store(db).bootstrap("owner", "long-test-password")
            app = create_app(db, "test-secret")
            client = app.test_client()
            base = "https://localhost"
            self.assertEqual(client.get("/branding", base_url=base).status_code, 403)
            client.get("/login", base_url=base)
            with client.session_transaction() as session:
                csrf = session["csrf"]
            self.assertEqual(client.post("/login", data={"username":"owner","password":"long-test-password"}, base_url=base).status_code, 400)
            self.assertEqual(client.post("/login", data={"username":"owner","password":"long-test-password","csrf":csrf}, base_url=base).status_code, 302)
            client.get("/", base_url=base)
            with client.session_transaction() as session:
                csrf = session["csrf"]
            profile = dict(companyName="Customer Co",productName="Ops",primaryColor="#234B70",accentColor="#159A80",supportEmail="support@example.invalid")
            self.assertEqual(client.post("/branding", data=dict(profile,csrf=csrf), base_url=base).status_code, 302)
            self.assertIn(b"Customer Co", client.get("/", base_url=base).data)
            self.assertIn(b"4 of 5 scrape targets reachable", client.get("/", base_url=base).data)
            self.assertEqual(Store(db).load_branding(), profile)
            client.post("/logout", data={"csrf":csrf}, base_url=base)
            self.assertEqual(client.get("/branding", base_url=base).status_code, 403)
