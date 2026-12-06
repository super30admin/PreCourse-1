class ListNode:
    """
    A node in a singly-linked list.
    """
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next
    
class SinglyLinkedList:
    def __init__(self):
        """
        Create a new singly-linked list.
        Takes O(1) time.
        """
        self.head = ListNode(0)
        self.tail = self.head

    def append(self, data):
        """
        Insert a new element at the end of the list.
        Takes O(1) time.
        """
        self.tail.next = ListNode(data)
        self.tail = self.tail.next

        
    def find(self, key):
        """
        Search for the first element with `data` matching
        `key`. Return the element or `None` if not found.
        Takes O(n) time.
        """
        curr = self.head.next
        while curr is not None:
            if curr.data == key:
                return curr.data
            curr = curr.next
        return None
        
    def remove(self, key):
        """
        Remove the first occurrence of `key` in the list.
        Takes O(n) time.
        """
        prev = self.head
        curr = self.head.next
        while curr is not None:
            if curr.data == key:
                prev.next = curr.next
                if curr is self.tail:
                    #checks whether you just removed the very last node.
                    self.tail = prev
                    #moves tail back to the new last node.
                return True
            prev = curr
            curr = curr.next
        return False
        
