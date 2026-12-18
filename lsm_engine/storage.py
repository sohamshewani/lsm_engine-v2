import numpy as np
from .config import CONFIG
from .utils import get_timestamp
from .bloom_filter import BloomFilter
from .wal import WriteAheadLog

class Storage:
    def __init__(self):
        self.bloom_filter = BloomFilter(CONFIG.BF_SIZE)
        self.write_log = WriteAheadLog()
        self.data = {}  # In-memory storage

    def write(self, key, value):
        try:
            timestamp = get_timestamp()
            self.write_log.append({'key': key, 'value': value, 'timestamp': timestamp})
            self.bloom_filter.add(key)
            self.data[key] = (value, timestamp)
        except Exception as e:
            print(f'Error writing to storage: {e}')

    def read(self, key):
        try:
            if self.bloom_filter.contains(key):
                return self.data.get(key)[0]
            else:
                return None
        except Exception as e:
            print(f'Error reading from storage: {e}')