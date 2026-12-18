import unittest
from lsm_engine.storage import Storage

class TestStorage(unittest.TestCase):
    def setUp(self):
        self.storage = Storage()

    def test_write_read(self):
        self.storage.write('key1', 'value1')
        self.assertEqual(self.storage.read('key1'), 'value1')
        self.assertIsNone(self.storage.read('key2'))

    def test_read_non_existent(self):
        self.assertIsNone(self.storage.read('non_existent_key'))