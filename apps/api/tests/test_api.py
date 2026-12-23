import os
import unittest
from unittest import mock

from fastapi.testclient import TestClient

from apps.api.acp import SESSIONS, handle_message
from apps.api.app import app
from apps.api.activepieces import configured_gateways


class ApiTests(unittest.TestCase):
    def setUp(self):
        SESSIONS.clear()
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

    def test_acp_session_lifecycle(self):
        created = handle_message({"jsonrpc": "2.0", "id": 3, "method": "session/new"})
        session_id = created["result"]["sessionId"]
        prompted = handle_message(
            {
                "jsonrpc": "2.0",
                "id": 4,
                "method": "session/prompt",
                "params": {"sessionId": session_id, "prompt": "hello"},
            }
        )
        self.assertEqual(prompted["result"]["stopReason"], "end_turn")
        handle_message(
            {
                "jsonrpc": "2.0",
                "id": 5,
                "method": "session/close",
                "params": {"sessionId": session_id},
            }
        )
        listed = handle_message({"jsonrpc": "2.0", "id": 6, "method": "session/list"})
        self.assertEqual(listed["result"]["sessions"][0]["status"], "closed")

    def test_api_token_auth_and_metrics(self):
        with mock.patch.dict(os.environ, {"RISHI_API_TOKEN": "secret"}, clear=False):
            unauthorized = self.client.post("/autonomous", json={"intent": "echo hi"})
            self.assertEqual(unauthorized.status_code, 401)
            authorized = self.client.post(
                "/autonomous",
                json={"intent": "echo hi", "approved": True},
                headers={"Authorization": "Bearer secret"},
            )
            self.assertEqual(authorized.status_code, 200)
            metrics = self.client.get(
                "/metrics", headers={"Authorization": "Bearer secret"}
            )
            self.assertIn("autonomous_requests", metrics.json())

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
