import sys
import unittest

sys.path.insert(0, "src")

from log_parser import parse_log_file


class TestLogParser(unittest.TestCase):

    def test_valid_log_file(self):

        logs = parse_log_file("logs/security.log")

        self.assertGreater(len(logs), 0)

        first_log = logs[0]

        self.assertIn("timestamp", first_log)
        self.assertIn("ip_address", first_log)
        self.assertIn("action", first_log)
        self.assertIn("username", first_log)


if __name__ == "__main__":
    unittest.main()