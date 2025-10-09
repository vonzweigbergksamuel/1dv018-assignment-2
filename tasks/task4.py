from tasks.task1 import LinkedList


class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [LinkedList() for _ in range(self.size)]

    def __len__(self):
        length = 0
        for chain in self.table:
            length += len(chain)
        return length

    def insert(self, value):
        index = self._hash(value)
        self.table[index].append(value)

    def _hash(self, value):
        return hash(value) % self.size

    def find(self, value):
        index = self._hash(value)
        current = self.table[index].head
        while current:
            if current.value == value:
                return True
            current = current.nxt
        return False

    def count_conflicts(self):
        conflicts = []
        for chain in self.table:
            conflicts.append(max(0, len(chain) - 1))
        return conflicts
