"""Repeat the unchanged 20-call acceptance threshold on fresh ledgers."""
from test_local import Checks
import unittest
import sys

if __name__ == '__main__':
    suite = unittest.TestSuite(Checks("test_race") for _ in range(100))
    result = unittest.TextTestRunner(failfast=True).run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
    print("100 ledgers, 2000 calls: 500 allow, 1500 global, 0 disabled; sums checked")
