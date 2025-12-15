#!python
from LinkedList import LinkedList

class HashTable(object):

    def __init__(self, num_buckets=8):
        """Initialize this hash table with the given initial size."""
        self.buckets = [LinkedList() for i in range(num_buckets)]

    def __str__(self):
        """Return a formatted string representation of this hash table."""
        items = ['{!r}: {!r}'.format(key, val) for key, val in self.items()]
        return '{' + ', '.join(items) + '}'

    def __repr__(self):
        """Return a string representation of this hash table."""
        return 'HashTable({!r})'.format(self.items())

    def _bucket_index(self, key):
        """Return the bucket index where the given key would be stored."""
        return hash(key) % len(self.buckets)

    def load_factor(self):
        """Return the load factor, the ratio of number of entries to buckets.
        Time complexity: O(n) where n is the total number of entries
        Space complexity: O(1)"""
        # Calculate total number of entries
        total_entries = sum(bucket.length() for bucket in self.buckets)
        # Return ratio of entries to buckets
        return total_entries / len(self.buckets) if len(self.buckets) > 0 else 0

    def items(self):
        """Return a list of all entries (key-value pairs) in this hash table."""
        # Collect all pairs of key-value entries in each of the buckets
        all_items = []
        for bucket in self.buckets:
            all_items.extend(bucket.items())
        return all_items

    def get(self, key):
        """Return the value associated with the given key, or raise KeyError.
        Best case running time: O(1) under what conditions? When the bucket is empty or key is at the head
        Worst case running time: O(n) under what conditions? When all entries hash to the same bucket (n = number of entries in that bucket)
        Average case: O(1) assuming good hash distribution
        Space complexity: O(1)"""
        # Find the bucket the given key belongs in
        bucket_index = self._bucket_index(key)
        bucket = self.buckets[bucket_index]

        # Find the entry with the given key in that bucket, if one exists
        node = bucket.find(key)
        if node is None:
            raise KeyError('Key not found: {!r}'.format(key))

        # Return the value (node.data is a tuple (key, value))
        return node.data[1]

    def set(self, key, value):
        """Insert the given key with its associated value.
        Best case running time: O(1) under what conditions? When bucket is empty or key is at head, and no resize needed
        Worst case running time: O(n) under what conditions? When all entries hash to same bucket (n = total entries), or when resize is needed
        Average case: O(1) assuming good hash distribution and infrequent resizing
        Space complexity: O(1) for the operation itself, O(n) if resize is triggered"""
        # Find the bucket the given key belongs in
        bucket_index = self._bucket_index(key)
        bucket = self.buckets[bucket_index]

        # Check if key already exists in the bucket
        node = bucket.find(key)
        if node is not None:
            # Update existing key-value pair
            node.data = (key, value)
        else:
            # Insert the new key-value entry into the bucket
            bucket.append((key, value))

        # Check if the load factor exceeds a threshold such as 0.75
        if self.load_factor() > 0.75:
            # If so, automatically resize to reduce the load factor
            # Double the number of buckets
            self._resize(len(self.buckets) * 2)

    def delete(self, key):
        """Delete the given key and its associated value, or raise KeyError.
        Best case running time: O(1) under what conditions? When key is at the head of the bucket
        Worst case running time: O(n) under what conditions? When all entries hash to same bucket (n = number of entries in that bucket)
        Average case: O(1) assuming good hash distribution
        Space complexity: O(1)"""
        # Find the bucket the given key belongs in
        bucket_index = self._bucket_index(key)
        bucket = self.buckets[bucket_index]

        # Find the entry with the given key in that bucket, if one exists
        if not bucket.delete(key):
            raise KeyError('Key not found: {!r}'.format(key))

    def _resize(self, new_size=None):
        """Resize this hash table's buckets and rehash all key-value entries.
        Should be called automatically when load factor exceeds a threshold
        such as 0.75 after an insertion (when set is called with a new key).
        Time complexity: O(n) where n is the total number of entries (must rehash all)
        Space complexity: O(n) for storing items temporarily and new bucket array"""
        # Store all current items
        all_items = self.items()

        # Create new buckets with the new size
        if new_size is None:
            new_size = len(self.buckets) * 2
        self.buckets = [LinkedList() for i in range(new_size)]

        # Rehash all items into new buckets
        for key, value in all_items:
            bucket_index = self._bucket_index(key)
            self.buckets[bucket_index].append((key, value))

def test_hash_table():
    ht = HashTable(4)
    print('HashTable: ' + str(ht))

    print('Setting entries:')
    ht.set('I', 1)
    print('set(I, 1): ' + str(ht))
    ht.set('V', 5)
    print('set(V, 5): ' + str(ht))

    print('buckets: ' + str(len(ht.buckets)))
    print('load_factor: ' + str(ht.load_factor()))
    ht.set('X', 10)
    print('set(X, 10): ' + str(ht))
    ht.set('L', 50)  # Should trigger resize
    print('set(L, 50): ' + str(ht))

    print('buckets: ' + str(len(ht.buckets)))
    print('load_factor: ' + str(ht.load_factor()))

    print('Getting entries:')
    print('get(I): ' + str(ht.get('I')))
    print('get(V): ' + str(ht.get('V')))
    print('get(X): ' + str(ht.get('X')))
    print('get(L): ' + str(ht.get('L')))

    print('Deleting entries:')
    ht.delete('I')
    print('delete(I): ' + str(ht))
    ht.delete('V')
    print('delete(V): ' + str(ht))
    ht.delete('X')
    print('delete(X): ' + str(ht))
    ht.delete('L')
    print('delete(L): ' + str(ht))

    print('buckets: ' + str(len(ht.buckets)))
    print('load_factor: ' + str(ht.load_factor()))