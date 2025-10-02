class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
        self.count = 0

    def __itr__(self):
        return self

    def __next__(self):
        if self.head is None:
            raise StopIteration
        else:
            current = self.head
            self.head = self.head.nxt
            return current.value

    def __len__(self):
        return self.count

    # Same as .len but assignment said to implement size()
    def size(self):
        return self.count

    def isEmpty(self):
        return self.count > 0

    def addFirst(self, value):
        self.count += 1
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.head.prv = new_node
            new_node.nxt = self.head
            self.head = new_node

    def addLast(self, value):
        self.count += 1
        new_node = Node(value)
        if self.tail is None:
            self.tail = new_node
            self.head = new_node
        else:
            self.tail.nxt = new_node
            new_node.prv = self.tail
            self.tail = new_node

    def removeFirst(self):
        self.head = self.head.nxt
        if self.head:
            self.head.prv = None
        else:
            self.tail = None

    def removeLast(self):
        self.tail = self.tail.prv
        if self.tail:
            self.tail.nxt = None
        else:
            self.head = None


class Node:
    def __init__(self, value):
        self.value = value
        self.prv = None
        self.nxt = None
