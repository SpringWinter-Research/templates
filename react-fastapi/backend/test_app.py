import unittest
from fastapi.testclient import TestClient
from main import app

class ApplicationTest(unittest.TestCase):
    def test_health_message_and_cors(self):
        with TestClient(app) as client:
            self.assertEqual(client.get("/health").json(), {"status": "ok"})
            self.assertEqual(client.get("/api/message").status_code, 200)
            response = client.get("/api/message", headers={"Origin": "https://untrusted.example"})
            self.assertNotIn("access-control-allow-origin", response.headers)
            self.assertEqual(client.get("/missing").status_code, 404)

if __name__ == "__main__":
    unittest.main()
