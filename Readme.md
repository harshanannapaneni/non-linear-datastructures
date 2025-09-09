# Python Non-Linear Data Structures

## Summary
This is a Python module implementing **non-linear data structures**—which are not pre-defined or built into the Python environment by default.  
Structures included: **Linked List, Stack, Queue, Binary Tree**.

## Features
- Modular classes for each data structure
- Simple, intuitive APIs
- Extensible architecture for future growth
- Sample unit tests for validation

## Project Structure
```text
mycollections/
├── __init__.py
├── linkedlist.py
├── stack.py
├── queue.py
├── tree.py
├── node.py
└── tests/
    └── test_linkedlist.py
```
## Usage

Installation
Place the `nonlinear_ds` directory within your Python project (no external dependencies required).

Example:
```code
from mycollections import LinkedList, Stack, Queue, BinaryTree

stack = Stack()
stack.push(10)
stack.push(20)
print(stack.pop()) # Output: 20
```
## Future Development

- Implement core algorithms: **BFS**, **DFS**, reverse a linked list, etc.
- Add the **Graph** data structure and utilities
- Expand test coverage for all classes

## Contributing

Contributions are welcome! Fork the repository, add features or bug fixes, and submit pull requests with clear explanations and test coverage.

## License

MIT License