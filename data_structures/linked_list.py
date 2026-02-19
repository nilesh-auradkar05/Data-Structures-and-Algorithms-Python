import gc
from typing import Any

class Node:
    def __init__(self, value: Any = None):
        if value:
            self.value = value
        else:
            self.value = None
        self.next = None

class LinkList:
    def __init__(self, element: Any = None):
        self.head = Node(value=element)

    def linklist_size(self):
        self.temp = self.head
        self.cnt = 0
        while self.temp.next is not None:
            self.cnt += 1
            self.temp = self.temp.next

        return self.cnt + 1
        
    def add_at_beginning(self, element):
        new_node = Node(value=element)
        if self.head:
            new_node.next = self.head
            self.head = new_node
            print(f"Added node {new_node.value} at beginning of linklist!")
            return
        
        print("Linklist is empty. adding node value as 1st value of linklist!")
        self.head = new_node

    def add_at_position(self, position, element):
        if position < 1:
            print("position should be >= 1")
            return
        
        if position == 1:
            self.add_at_beginning(element=element)
            return
        
        new_node = Node(value=element)
        self.temp = self.head
        for i in range(1, position-1):
            if self.temp is None or self.temp.next is None:
                print("Index larger than current linklist size. Adding node at end of the linklist.")
                self.add_at_end(element=element)
                return
        
            self.temp = self.temp.next
            
        new_node.next = self.temp.next
        self.temp.next = new_node

    def add_at_end(self, element):
        new_node = Node(value=element)
        if self.head:
            self.temp = self.head
            while self.temp.next is not None:
                self.temp = self.temp.next

            self.temp.next = new_node

        else:
            print("No elements in linklist. Adding node as 1st node of linklist.")
            self.head = new_node

    def delete_node_from_beginning(self):
        if self.head:
            temp = self.head
            self.head = self.head.next
            try:
                del temp
                gc.collect()
                print("Deleted node successfully!")
            except Exception as e:
                print(f"error deleting node from beginning: {e}")

        else:
            print("Linklist is empty!")

    def delete_node_by_value(self, value):
        temp = self.head
        while temp.next is not None:
            if temp.value == value:
                break
            temp = temp.next

        if temp.value != value and temp.next is None:
            print(f"{value} not present in linklist")
            return
        if temp.next.next is not None:
            try:
                temp.next = temp.next.next
                temp_node = temp.next
                del temp_node
                gc.collect()
                print("Node deleted!")
                return
            except Exception as e:
                print(f"Deleting node by value at position error due to: {e}")
        temp_node = temp.next
        del temp_node
        gc.collect()
        print("Node removed!")

    def delete_node_from_end(self):
        if self.head:
            if self.head.next is None:
                print("Only one node in linklist!")
                del self.head
                gc.collect()
                print("Node deleted")
            else:
                self.temp = self.head
                while self.temp.next is not None:
                    self.temp = self.temp.next

                temp_node = self.temp
                del temp_node
                gc.collect()
                print("Node deleted")

        else:
            print("LinkList is empty!")

    def display_linklist(self):
        if self.head is not None:
            self.temp = self.head
            if self.temp.next is None:
                print(f"Only 1 node in linklist: {self.temp.value}")
            else:
                while self.temp.next is not None:
                    print(f"{self.temp.value} ==>", end=" ")
                    self.temp = self.temp.next

                print(f"{self.temp.value}", end="\n")
        else:
            print("Linkedlist is empty!")

if __name__ == "__main__":
    linklist = LinkList(5)
    linklist.display_linklist()

    linklist.add_at_beginning(11)
    linklist.display_linklist()

    linklist.add_at_beginning(12)
    linklist.display_linklist()

    linklist.add_at_end(34)
    linklist.display_linklist()

    linklist.add_at_end(44)
    linklist.display_linklist()

    linklist.add_at_position(3, 102)
    linklist.display_linklist()

    linklist.add_at_position(3, 55)
    linklist.display_linklist()

    linklist.delete_node_from_beginning()
    linklist.display_linklist()

    linklist.delete_node_by_value(104)
    linklist.display_linklist()

    linklist.delete_node_from_end()
    linklist.display_linklist()

