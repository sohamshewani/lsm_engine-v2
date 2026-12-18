import numpy as np

class BloomFilter:
    def __init__(self, size):
        self.size = size
        self.bit_array = np.zeros(self.size, dtype=bool)

    def add(self, key):
        hash_values = [hash(key) % self.size, hash(key * 2) % self.size, hash(key * 3) % self.size]
        for hash_val in hash_values:
            self.bit_array[hash_val] = True

    def contains(self, key):
        hash_values = [hash(key) % self.size, hash(key * 2) % self.size, hash(key * 3) % self.size]
        for hash_val in hash_values:
            if not self.bit_array[hash_val]:
                return False
        return True