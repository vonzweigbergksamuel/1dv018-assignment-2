class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def append(self, value):
        self.count += 1
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.nxt = new_node
            self.tail = new_node

    def prepend(self, value):
        self.count += 1
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.nxt = self.head
            self.head = new_node

    def pop(self, value):
        if self.head is None:
            raise ValueError("Value not found")

        if self.head.value is value:
            self.head = self.head.nxt
            if self.head is None:
                self.tail = None
            self.count -= 1
            return

        current = self.head
        while current.nxt is not None and current.nxt.value is not value:
            current = current.nxt

        if current.nxt is None:
            raise ValueError("Value not found")

        current.nxt = current.nxt.nxt
        if current.nxt is None:
            self.tail = current
        self.count -= 1

    def __len__(self):
        return self.count


class Node:
    def __init__(self, value):
        self.value = value
        self.nxt = None
