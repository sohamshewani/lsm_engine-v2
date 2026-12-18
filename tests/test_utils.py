import unittest
from lsm_engine.utils import get_timestamp

class TestUtils(unittest.TestCase):
    def test_timestamp(self):
        timestamp = get_timestamp()
        self.assertIsInstance(timestamp, int)
        self.assertGreater(timestamp, 0)