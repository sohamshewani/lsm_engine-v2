import unittest
from lsm_engine.config import CONFIG

class TestConfig(unittest.TestCase):
    def test_bf_size(self):
        self.assertEqual(CONFIG.BF_SIZE, 10000)