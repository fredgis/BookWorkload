import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from greengrid_saas import create_app
from scoring import load_sample


class ServiceTest(unittest.TestCase):
    def test_health_is_public_but_sample_data_is_not_an_authentication_bypass(self):
        with patch.dict("os.environ", TENANT_ID="sample", API_CLIENT_ID="sample-api"):
            client = TestClient(create_app())
        self.assertEqual(client.get("/health").json(), {"status": "ok"})
        response = client.post("/score", json=load_sample().model_dump())
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.headers["www-authenticate"], "Bearer")
