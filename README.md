# 1dv018 Assignment 2

Samuel von Zweigbergk - sv222rr

## Requirements

- Python 3.13+

## Using UV

- Install uv: see `https://docs.astral.sh/uv/getting-started/installation/`
- Sync dependencies and create venv: `uv sync`
- Run the program `uv run main.py`

## Using PIP

- Install dependencies: `pip install matplotlib`
- Run the program `python main.py`

## Optional (dev tools)

- Lint/format: `pip install ruff`
- `ruff check`
- `ruff format`

## Notes

### Overview

This assignment implements a small suite of classic data structures. The run logs showcase list, deque, tree, and hash table behaviour, and conclude with a collision analysis for a vehicle hash function.

### Code map

- `tasks/task1.py` - Singly linked list with append/prepend/pop and length tracking.
- `tasks/task2.py` - Double-ended queue built on a doubly linked list.
- `tasks/task3.py` - Binary search tree with add/remove/traversal helpers.
- `tasks/task4.py` - Separate-chaining hash table using linked lists as buckets.
- `tasks/task5.py` - Vehicle model with registration-based hashing and a generator helper.
- `main.py` - Runs task demos and the vehicle hash experiment.

### Results and conclusions

- **LinkedList** - append/prepend produce the expected ordering; `pop` shrinks the list and updates the tail when removing the last element.
- **Deque** - demonstrates front/back pushes and pops while keeping head/tail links consistent.
- **BinarySearchTree** - add/remove operations maintain ordering; height and traversal outputs reflect the resulting tree.
- **HashTable (strings)** - shows bucket conflict counts after inserting a small word set.
- **Vehicle hash experiment** - inserts 40 generated vehicles into a 23-bucket table across several seeds; logs total collisions, maximum chain length, empty buckets, and average chain length for each run plus aggregated averages.

### Array list pros & cons

- **Pros** - constant-time indexing, compact storage without pointer overhead, ideal when the size stays stable or only grows occasionally.
- **Cons** - resizing demands copying into a new array, inserting/removing in the middle requires shifting later elements, often keeps spare capacity in memory to amortize future growth.

### Task 5 log breakdown

- `seed` - random seed passed to the generator so runs are reproducible.
- `conflicts` - sum of extra nodes beyond the first in each bucket; higher values mean more collisions overall.
- `max_chain` - size of the deepest bucket; indicates worst-case lookup length.
- `empty` - number of buckets that stayed unused; fewer empty buckets imply a more even spread.
- `avg_chain` - mean chain length among buckets that received entries; reflects typical traversal depth.
- `avg_conflict` - conflicts divided by total buckets; quick per-bucket collision average.

### Reproducing the logs

- Run the program with `uv run main.py` (or `python main.py`).
- Review the printed output for each task and the final hash experiment summary.
