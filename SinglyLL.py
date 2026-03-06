# Singly Linked List Implementation in Python
# Author: Vaibhav Thakur


class Node:
    """
    Node class represents a single element in the linked list.
    Each node contains:
    - data : value stored
    - next : reference to the next node
    """

    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    """
    Singly Linked List class containing multiple operations:
    - Insert at Beginning
    - Insert at End
    - Insert after a specific value
    - Delete a node
    - Print the list
    """

    def __init__(self):
        self.head = None


    # Insert node at the end
    def insert_at_end(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node


    # Insert node at beginning
    def insert_at_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node


    # Insert node after a specific value
    def insert_after(self, value, target):
        temp = self.head

        while temp:
            if temp.data == target:
                new_node = Node(value)
                new_node.next = temp.next
                temp.next = new_node
                return
            temp = temp.next

        print("Value not found in list")


    # Delete node with specific value
    def delete(self, value):

        if self.head is None:
            return

        # If head node needs to be deleted
        if self.head.data == value:
            self.head = self.head.next
            return

        prev = None
        temp = self.head

        while temp:
            if temp.data == value:
                prev.next = temp.next
                return

            prev = temp
            temp = temp.next

        print("Value not found")


    # Print linked list
    def print_list(self):

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# ------------------- Driver Code -------------------

if __name__ == "__main__":

    ll = SinglyLinkedList()

    ll.insert_at_end(10)
    ll.insert_at_end(20)
    ll.insert_at_end(30)

    ll.insert_at_beginning(5)

    ll.insert_after(40, 20)

    ll.delete(30)

    ll.print_list()
