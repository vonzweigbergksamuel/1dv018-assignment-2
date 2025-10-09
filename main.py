from tasks.task1 import LinkedList
from tasks.task2 import Deque
from tasks.task3 import BinarySearchTree
from tasks.task4 import HashTable


def main():
    linked = LinkedList()
    for value in [2, 3, 4]:
        linked.append(value)
    linked.prepend(1)
    linked.pop(3)

    node = linked.head
    linked_values = []
    while node:
        linked_values.append(str(node.value))
        node = node.nxt
    print("LinkedList:", " -> ".join(linked_values), "size:", len(linked))

    deque = Deque()
    for value in ["a", "b", "c"]:
        deque.addLast(value)
    deque.addFirst("z")
    deque.removeLast()

    node = deque.head
    deque_values = []
    while node:
        deque_values.append(str(node.value))
        node = node.nxt
    print("Deque:", " <-> ".join(deque_values), "size:", deque.size())

    tree = BinarySearchTree()
    for value in [7, 3, 9, 1, 5, 8, 10]:
        tree.add(value)
    tree.remove(3)
    print("BST size:", tree.size())
    print("BST height:", tree.height())
    print("BST in-order:", tree.in_order(tree.root).strip())

    table = HashTable(size=5)
    for word in ["apple", "banana", "apricot", "grape", "berry", "melon"]:
        table.insert(word)
    print("HashTable length:", len(table))
    print("HashTable find apple:", table.find("apple"))
    print("HashTable find kiwi:", table.find("kiwi"))
    print("HashTable conflicts:", table.count_conflicts())


if __name__ == "__main__":
    main()
