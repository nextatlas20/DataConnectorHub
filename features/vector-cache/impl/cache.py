"""Small LRU cache for embedding vectors."""

from collections import OrderedDict


class VectorCache:
    def __init__(self, capacity: int = 256):
        self.capacity = capacity
        self._store = OrderedDict()

    def get(self, key):
        if key not in self._store:
            return None
        self._store.move_to_end(key)
        return self._store[key]

    def put(self, key, vector):
        self._store[key] = vector
        self._store.move_to_end(key)
        while len(self._store) > self.capacity:
            self._store.popitem(last=False)
