class WriteAheadLog:
    def __init__(self):
        self.entries = []

    def append(self, entry):
        self.entries.append(entry)

    def get_entries(self):
        return self.entries

    def __len__(self):
        return len(self.entries)