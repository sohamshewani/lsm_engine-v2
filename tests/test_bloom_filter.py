import unittest
from lsm_engine.bloom_filter import BloomFilter

class TestBloomFilter(unittest.TestCase):
    def setUp(self):
        self.filter = BloomFilter(10000)

    def test_add_contains(self):
        self.filter.add('key1')
        self.assertTrue(self.filter.contains('key1'))
        self.assertFalse(self.filter.contains('non_existent_key'))