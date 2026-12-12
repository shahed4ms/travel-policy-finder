import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("policy_finder.py")


class PolicyFinderTests(unittest.TestCase):
    def run_cli(self, query):
        return subprocess.run(
            [sys.executable, str(SCRIPT), query],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    def test_finds_cited_hotel_policy(self):
        self.assertEqual(
            self.run_cli("hotel receipts"),
            "[TR-01] Hotel receipts: Submit an itemized hotel invoice within 14 days of the trip.",
        )

    def test_operator_like_input_cannot_return_unrelated_policies(self):
        self.assertEqual(self.run_cli('" OR *'), "No matching policy found.")


if __name__ == "__main__":
    unittest.main()
