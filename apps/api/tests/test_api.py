import os
import unittest
from unittest import mock

from fastapi.testclient import TestClient

from apps.api.acp import handle_message
from apps.api.app import app
from apps.api.activepieces import configured_gateways


class ApiTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_autonomous_requires_approval(self):
        response = self.client.post("/autonomous", json={"intent": "echo hello"})
        self.assertEqual(response.json()["status"], "awaiting_approval")

    def test_autonomous_completed(self):
        response = self.client.post(
            "/autonomous", json={"intent": "echo hello", "approved": True}
        )
        payload = response.json()
        self.assertEqual(payload["status"], "completed")
        self.assertEqual(payload["results"][0]["result"]["message"], "hello")

    def test_acp_initialize(self):
        response = handle_message({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(response["result"]["protocolVersion"], 1)

    def test_acp_prompt(self):
        response = handle_message(
            {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "session/prompt",
                "params": {"prompt": "hello"},
            }
        )
        self.assertEqual(response["result"]["stopReason"], "end_turn")

    def test_gateways(self):
        with mock.patch.dict(
            os.environ,
            {"METAMCP_URL": "http://localhost:3000", "ACTIVEPIECES_MCP_URL": "http://localhost:8080/mcp"},
            clear=False,
        ):
            names = {gateway["name"] for gateway in configured_gateways()}
        self.assertIn("metamcp", names)
        self.assertIn("activepieces", names)


if __name__ == "__main__":
    unittest.main()
