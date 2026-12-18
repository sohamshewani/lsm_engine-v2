import unittest
from lsm_engine.wal import WriteAheadLog

class TestWriteAheadLog(unittest.TestCase):
    def setUp(self):
        self.log = WriteAheadLog()

    def test_append_get_entries(self):
        self.log.append({'key': 'key1', 'value': 'value1', 'timestamp': 1})
        self.log.append({'key': 'key2', 'value': 'value2', 'timestamp': 2})
        self.assertEqual(len(self.log.get_entries()), 2)

    def test_length(self):
        self.log.append({'key': 'key1', 'value': 'value1', 'timestamp': 1})
        self.assertEqual(len(self.log), 1)