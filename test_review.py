import subprocess
import sys
import unittest

class TestReview(unittest.TestCase):
    def setUp(self):
        result = subprocess.run(
            [sys.executable, "review.py"],
            capture_output=True, text=True, check=True
        )
        self.output = result.stdout
    def test_departed_employee(self):
        self.assertIn("disable blake", self.output)

    def test_orphaned_account(self):
        self.assertIn("review temp1", self.output)

    def test_excess_permission(self):
        self.assertIn("remove edit_servers from avery", self.output)

    def test_separation_of_duties(self):
        self.assertIn("avery can both create and approve", self.output)

if __name__=="__main__":
    unittest.main()