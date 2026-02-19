import gc
from typing import Any

class Node:
    def __init__(self, value: Any = None):
        self.value = value
        self.prev = None
        self.next = None

class CicularLL:
    def __init__(self, value):
        self.head = Node(value=value)
        self.head.next = self.head
        self.head.prev = self.head
        print(f"Linkelist initialized with node {self.head.value}")

    def ll_size(self):
        if not self.head:
            return 0
        cnt = 1
        temp = self.head
        while temp.next is not self.head:
            cnt += 1
            temp = temp.next

        return cnt
        
    def _enforce_circularLL(self):
        temp = self.head
        while temp.next is not self.head:
            temp = temp.next

        self.head.prev = temp
        temp.next = self.head

    def display_ll(self):
        if not self.head:
            print("Empty Linklist.")
            return

        temp = self.head
        while temp.next is not self.head:
            print(f"{temp.value} ==> ", end=" ")
            temp = temp.next

        print(temp.value)

    def add_at_beginning(self, value):
        new_node = Node(value=value)
        
        if not self.head:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node
            return
        
        last_node = self.head.prev

        new_node.next = self.head
        new_node.prev = last_node
        last_node.next = new_node
        self.head.prev = new_node

        self.head = new_node
        print("Node added at beginning of the linklist!")

    def add_at_end(self, value):
        new_node = Node(value=value)
        if self.head.next is self.head:
            new_node.prev = self.head
            new_node.next = self.head
            self.head.next = new_node
            self.head.prev = new_node
            print("Node added at End of linklist!")
            return
        
        temp = self.head
        while temp.next is not self.head:
            temp = temp.next

        new_node.prev = temp
        temp.next = new_node
        new_node.next = self.head
        self.head.prev = new_node
        print("Node Added!")

    def add_at_position(self, position, value):
        ll_size = self.ll_size()
        
        if position < 1:
            print("Position should be greater than equal to 1.")
            return
        
        if position == 1:
            self.add_at_beginning(value=value)
            return
        
        if position > ll_size:
            print(f"position {position} greater than linklist size {ll_size}. Adding node to end of the list")
            self.add_at_end(value=value)
            return
        
        if position - 1 == ll_size:
            self.add_at_end(value=value)
        
        new_node = Node(value=value)
        temp = self.head
        for _ in range(1, position - 1):
            temp = temp.next

        new_node.next = temp.next
        temp.next.prev = new_node
        temp.next = new_node
        new_node.prev = temp
        print("Node Added!")

    def delete_from_beginning(self):
        node = self.head
        self.head = node.next
        self.head.prev = node.prev
        node.prev.next = self.head
        try:
            del node
            gc.collect()
            print("Node Deleted from begging!")
        except Exception as e:
            print(e)

    def delete_from_end(self):
        if not self.head:
            print("linklist is empty!")
            return
        
        temp = self.head
        while temp.next.next is not self.head:
            temp = temp.next

        node = temp.next
        temp.next = temp.next.next
        self.head.prev = temp.next.prev

        try:
            del node
            gc.collect()
            print("Node Deleted from end!")
        except Exception as e:
            print(e)

    def delete_by_value(self, value):
        flag = False

        if self.head.value == value:
            self.delete_from_beginning()
            return
        
        temp = self.head
        while temp.next is not self.head:
            if temp.value == value:
                flag = True
                break

            temp = temp.next

        if flag:
            if temp.next is None:
                self.delete_from_end()
                return
            
            temp.prev.next = temp.next
            temp.next = temp.next.next

            try:
                del temp
                gc.collect()
                print(f"Node Deleted with value {value}")
                return
            except Exception as e:
                print(e)

        print(f"Node with value {value} not found!")
    
    def delete_by_position(self, position):
        ll_size = self.ll_size()

        if position > ll_size:
            print(f"Position {position} greater than linklist size {ll_size}")
            return
        
        if position == 1:
            self.delete_from_beginning()
            return
        
        if position == ll_size:
            self.delete_from_end()
            return
        
        temp = self.head
        for _ in range(1, position):
            temp = temp.next

        temp.prev.next = temp.next
        temp.next.prev = temp.prev
        try:
            del temp
            gc.collect()
            print(f"Node deleted at position {position}")
        except Exception as e:
            print(e)

    def search_node_by_value(self, value):
        flag = False
        position = 0
        if self.head.value == value:
            print(f"Value {value} found at position {position}")

        temp = self.head
        while temp.next is not self.head:
            if temp.value == value:
                flag = True
                position += 1
                break
            position += 1
            temp = temp.next

        if temp.next.value == value:
            print(f"Node with Value {value} found at position {position}")

        if flag:
            print(f"Node with Value {value} found at position {position}")
            return
        print(f"Node not found with value {value}")

    def return_node_value_by_position(self, position):
        ll_size = self.ll_size()
        
        if position > ll_size:
            print(f"Position {position} is greater than linklis size {ll_size}")
            return
        
        if position == 1:
            print(f"Node with value {self.head.value} found at position {position}")
            return
        
        temp = self.head
        for _ in range(1, position):
            temp = temp.next

        print(f"Node with Value {temp.value} found at position {position}")

if __name__ == "__main__":
    linklist = CicularLL(5)
    linklist.display_ll()

    print("Adding node at beginning of linklist: ")
    linklist.add_at_beginning(10)
    linklist.display_ll()
    linklist.add_at_beginning(20)
    linklist.display_ll()

    print("Adding node at end of the linklist: ")
    linklist.add_at_end(100)
    linklist.display_ll()
    linklist.add_at_end(110)
    linklist.display_ll()

    print("Adding node at given position: ")
    linklist.add_at_position(3, 1000)
    linklist.display_ll()

    print("Testing to add node at end with add_at_position method: ")
    linklist.add_at_position(1000, 120)
    linklist.display_ll()

    print("Test to add noe at beginning of the linklist using add_node_at_position: ")
    linklist.add_at_position(1, 6000)
    linklist.display_ll()

    print("Search node by value: ")
    linklist.search_node_by_value(1000)

    print("Testing non existing value retrieval: ")
    linklist.search_node_by_value(10000)

    print("Deleted node from beginning: ")
    linklist.delete_from_beginning()
    linklist.display_ll()

    print("Deleting node from end: ")
    linklist.delete_from_end()
    linklist.display_ll()

    print("Deleting node by value: ")
    linklist.delete_by_value(100)
    linklist.display_ll()

    print("Testing deleting no existing value: ")
    linklist.delete_by_value(5000)
    linklist.display_ll()

    print("Deleting node by position")
    linklist.delete_by_position(3)
    linklist.display_ll()

    print("Testing deleting no existing position")
    linklist.delete_by_position(10000)
    linklist.display_ll()

    print("Return node value by position: ")
    linklist.return_node_value_by_position(3)
    linklist.display_ll()

    print("Testing return node value by invaliding position: ")
    linklist.return_node_value_by_position(1000)
    linklist.display_ll()
