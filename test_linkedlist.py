import unittest
from linkedlist import LinkedList # After from put the exact location where the module is. 
                                  # For now I am putting it in the same folder for ease of use.

class TestLinkedList(unittest.TestCase):
    def test_insert_and_remove(self):
        ll = LinkedList()
        ll.insert_at_begin(1)
        ll.insert_at_end(2)
        ll.insert_at_end(3)
        ll.remove_node(2)

        contents = []
        current = ll.head

        while current:
            contents.append(current.data)
            current = current.next
            
        self.assertEqual(contents, [1,3])

if __name__ =='__main__':
    unittest.main()


