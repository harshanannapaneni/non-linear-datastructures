from node import Node

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_begin(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        
        current.next = new_node

    def remove_node(self, data):
        current = self.head()

        if current and current.data == data:
            self.head = current.next
            return
        while current and current.next:
            if current.next.data == data:
                current.next = current.next.next
                return
            current = current.next

    def print_ll(self):
        current = self.head
        while current:
            print(current.data + "-->",end=' ')
            current = current.next
        print()
        