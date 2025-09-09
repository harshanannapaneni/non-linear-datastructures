from .node import Node

class Stack:
    def __init__(self):
        self.head = Node("head")
        self.size = 0

    def __str__(self):
        cur = self.head.next
        out = ""
        while cur:
            out += str(cur.data) + "->"
            cur = cur.next
        return out[:-2] if out else ""

    def is_empty(self):
        return self.size == 0

    def push(self, value):
        node = Node(value)
        node.next = self.head.next
        self.head.next = node
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise Exception("Stack is empty")
        remove = self.head.next
        self.head.next = remove.next
        self.size -= 1
        return remove.data

    def peek(self):
        if self.is_empty():
            return None
        return self.head.next.data
