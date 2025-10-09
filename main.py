from tasks.task1 import LinkedList
from tasks.task2 import Deque
from tasks.task3 import BinarySearchTree
from tasks.task4 import HashTable
from tasks.task5 import generate_vehicles


def main():
    print("\n", "Task 1:")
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
    print("===========================", "\n")

    print("Task 2:")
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
    print("===========================", "\n")

    print("Task 3:")
    tree = BinarySearchTree()
    for value in [7, 3, 9, 1, 5, 8, 10]:
        tree.add(value)
    tree.remove(3)
    print("BST size:", tree.size())
    print("BST height:", tree.height())
    print("BST in-order:", tree.in_order(tree.root).strip())
    print("===========================", "\n")

    print("Task 4:")
    table = HashTable(size=5)
    for word in ["apple", "banana", "apricot", "grape", "berry", "melon"]:
        table.insert(word)
    print("HashTable length:", len(table))
    print("HashTable find apple:", table.find("apple"))
    print("HashTable find kiwi:", table.find("kiwi"))
    print("HashTable conflicts:", table.count_conflicts())
    print("===========================", "\n")

    print("Task 5:")
    vehicle_count = 40
    table_size = 23
    seeds = (1234, 5678, 9012, 3456)

    summaries = []
    for seed in seeds:
        vehicles = generate_vehicles(vehicle_count, seed=seed)
        table = HashTable(size=table_size)
        for vehicle in vehicles:
            table.insert(vehicle)
        conflicts = table.count_conflicts()
        chain_lengths = [len(chain) for chain in table.table]
        total_conflicts = sum(conflicts)
        max_chain = max(chain_lengths, default=0)
        occupied = sum(1 for length in chain_lengths if length)
        avg_chain = (sum(chain_lengths) / occupied) if occupied else 0
        avg_conflict = total_conflicts / table_size
        print(
            f" seed {seed}: conflicts={total_conflicts}, max_chain={max_chain}, "
            f"empty={table_size - occupied}, avg_chain={avg_chain:.2f}, "
            f"avg_conflict={avg_conflict:.2f}"
        )
        summaries.append(
            (total_conflicts, max_chain, table_size - occupied, avg_conflict)
        )
    if summaries:
        mean_conflicts = sum(item[0] for item in summaries) / len(summaries)
        mean_max_chain = sum(item[1] for item in summaries) / len(summaries)
        mean_empty = sum(item[2] for item in summaries) / len(summaries)
        mean_avg_conflict = sum(item[3] for item in summaries) / len(summaries)
        print(
            f" avg: conflicts={mean_conflicts:.2f}, max_chain={mean_max_chain:.2f}, "
            f"empty={mean_empty:.2f}, avg_conflict={mean_avg_conflict:.2f}"
        )
    print("===========================", "\n")


if __name__ == "__main__":
    main()
