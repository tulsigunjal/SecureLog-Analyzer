import sys
import unittest

sys.path.insert(0, "src")

from detector import detect_brute_force


class TestBruteForceDetection(unittest.TestCase):

    def test_brute_force_detected(self):

        logs = [
            {
                "timestamp": "2026-08-10 09:18:12",
                "ip_address": "192.168.1.20",
                "action": "LOGIN FAILED",
                "username": "admin"
            },
            {
                "timestamp": "2026-08-10 09:18:15",
                "ip_address": "192.168.1.20",
                "action": "LOGIN FAILED",
                "username": "admin"
            },
            {
                "timestamp": "2026-08-10 09:18:18",
                "ip_address": "192.168.1.20",
                "action": "LOGIN FAILED",
                "username": "admin"
            },
            {
                "timestamp": "2026-08-10 09:18:21",
                "ip_address": "192.168.1.20",
                "action": "LOGIN FAILED",
                "username": "admin"
            },
            {
                "timestamp": "2026-08-10 09:18:24",
                "ip_address": "192.168.1.20",
                "action": "LOGIN FAILED",
                "username": "admin"
            }
        ]

        result = detect_brute_force(logs)

        self.assertIn("192.168.1.20", result)
        self.assertEqual(
            result["192.168.1.20"]["risk"],
            "HIGH"
        )


if __name__ == "__main__":
    unittest.main()