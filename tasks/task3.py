class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.count = 0

    def _add(self, node, value):
        if node is None:
            return Node(value)

        if node.value > value:
            node.left = self._add(node.left, value)
        elif node.value < value:
            node.right = self._add(node.right, value)

        return node

    def add(self, value):
        self.count += 1
        self.root = self._add(self.root, value)

    def _remove(self, node, value):
        if node is None:
            return None

        if node.value > value:
            node.left = self._remove(node.left, value)
        elif node.value < value:
            node.right = self._remove(node.right, value)
        else:
            if node.right is None:
                return node.left
            if node.left is None:
                return node.right

            node.value = self._min(node.right)
            node.right = self._remove(node.right, value)

        return node

    def remove(self, value):
        self.count -= 1
        self.root = self._remove(self.root, value)

    def _min(self, node):
        if node.left is None:
            return node.value
        else:
            return self._min(node.left)

    def _contains(self, node, value):
        if node is None:
            return False

        if node.value > value:
            return self._contains(node.left, value)
        elif node.value < value:
            return self._contains(node.right, value)
        else:
            return True

    def __contains__(self, value):
        return self._contains(self.root, value)

    def _height(self, node):
        if node is None:
            return -1
        else:
            return 1 + max(self._height(node.left), self._height(node.right))

    def height(self):
        return self._height(self.root)

    def size(self):
        return self.count

    def in_order(self, node):
        if node is None:
            return ""
        else:
            string = self.in_order(node.left)
            string += f" {node.value}"
            string += self.in_order(node.right)
            return string

    def pre_order(self, node):
        if node is None:
            return ""
        else:
            string = f" {node.value}"
            string += self.pre_order(node.left)
            string += self.pre_order(node.right)
            return string

    def post_order(self, node):
        if node is None:
            return ""
        else:
            string = self.post_order(node.left)
            string += self.post_order(node.right)
            string += f" {node.value}"
            return string

    def remove_nth_largest(self, value):
        list = int(self.in_order(self.root).split())
        to_remove = self.count - value

        self.remove(list[to_remove])


class Node:
    def __init__(self, value):
        self.value = value
        self.right = None
        self.left = None
