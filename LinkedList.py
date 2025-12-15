class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    """Implements a basic linked list"""
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, new_data):
        new_node = Node(new_data)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        self.tail = new_node

    def prepend(self, new_data):
        new_node = Node(new_data)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.next = self.head
        self.head = new_node

    def delete_from_head(self):
        if self.head is not None:
            self.head = self.head.next
            if self.head is None:  # If list became empty
                self.tail = None

    def delete_from_tail(self):
        if self.head is None:
            return
        if self.head == self.tail:  # Only one item
            self.head = None
            self.tail = None
            return

        current = self.head
        # get the one right before the tail
        while current.next != self.tail:
            current = current.next
        self.tail = current
        current.next = None

    def print_list(self):
        current = self.head
        while current != None:
            print(current.data)
            current = current.next

    def length(self):
        length = 0
        current = self.head
        while current != None:
            length += 1
            current = current.next
        return length

    def find(self, key):
        current = self.head
        while current != None:
            # Assuming data is a tuple (key, value) for Hash Table usage
            if current.data[0] == key:
                return current
            current = current.next
        return None

    def items(self):
        items = []
        current = self.head
        while current != None:
            items.append(current.data)
            current = current.next
        return items

    def delete(self, key):
        """Delete the node with the given key from the linked list.
        Returns True if key was found and deleted, False otherwise.
        Time complexity: O(n) where n is the length of the list
        Space complexity: O(1)"""
        # Handle empty list
        if self.head is None:
            return False

        # Handle deletion from head
        if self.head.data[0] == key:
            self.head = self.head.next
            # If list becomes empty, update tail
            if self.head is None:
                self.tail = None
            return True

        # Find the node to delete
        current = self.head
        while current.next is not None:
            if current.next.data[0] == key:
                # Found the node to delete
                # If it's the tail, update tail
                if current.next == self.tail:
                    self.tail = current
                # Skip the node
                current.next = current.next.next
                return True
            current = current.next

        # Key not found
        return False