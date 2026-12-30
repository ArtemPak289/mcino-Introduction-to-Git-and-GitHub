import subprocess
import unittest
from decimal import Decimal
from pathlib import Path

from compound_interest import compound_interest

HERE = Path(__file__).resolve().parent


class InterestTests(unittest.TestCase):
    def test_balance(self):
        self.assertEqual(
            compound_interest(Decimal(1000), 2, Decimal(5)), Decimal("1102.50")
        )

    def test_zero_years(self):
        self.assertEqual(compound_interest(100, 0, 7), 100)

    def test_fraction(self):
        child = subprocess.run(
            ["bash", "simple-interest.sh"],
            cwd=HERE,
            input="1000\n5.5\n1.5\n",
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("82.50", child.stdout)
        self.assertIn("1082.50", child.stdout)

    def test_invalid(self):
        for cmd in (
            ["bash", "simple-interest.sh"],
            ["python3", "compound_interest.py"],
        ):
            child = subprocess.run(
                cmd,
                cwd=HERE,
                input="100\n-2\n10\n",
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertNotEqual(child.returncode, 0)
