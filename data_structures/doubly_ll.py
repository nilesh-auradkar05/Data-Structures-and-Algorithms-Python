import gc
from typing import Any

class Node:
    def __init__(self, element: Any = None):
        self.value = element
        self.prev = None
        self.next = None
        
class DoublyLL:
    def __init__(self, element: Any = None):
        new_node = Node(element=element)
        self.head = new_node
    
    def add_node_at_beginning(self, element):
        new_node = Node(element=element)
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def ll_size(self):
        cnt = 0
        temp = self.head
        while temp.next is not None:
            cnt += 1
            temp = temp.next

        return cnt+1

    def add_node_at_end(self, element):
        if self.head:
            temp = self.head
            while temp.next is not None:
                temp = temp.next

            new_node = Node(element=element)
            temp.next = new_node
            new_node.prev = temp

        else:
            print("linklist is empty. adding node as 1st node of list")
            self.add_node_at_beginning(element=element)

    def add_node_at_position(self, position, element):
        ll_len = self.ll_size()
        
        if position < 1:
            print("position should be >= 1")
            return
        
        if position == 1:
            self.add_node_at_beginning(element=element)
            return
        
        if position >= ll_len:
            print("position >= len of linklist. adding node at end")
            self.add_node_at_end(element=element)
            return
        
        temp = self.head

        for _ in range(1, position - 1):
            temp = temp.next

        new_node = Node(element=element)
        new_node.next = temp.next
        temp.next.prev = new_node
        temp.next = new_node
        new_node.prev = temp

    def delete_node_from_beginning(self):
        if self.head:
            if self.head.next is None:
                print("Only one node in the linklist!")
                try:
                    del self.head
                    gc.collect()
                    print("The Only node deleted!")
                    return
                except Exception as e:
                    print(e)
            
            temp = self.head
            self.head = self.head.next
            try:
                del temp
                gc.collect()
                print("Node deleted from beginning of the linklist!")
                return
            except Exception as e:
                print(e)
        
        print("Linklist is empty!")

    def delete_node_from_end(self):
        if self.head:
            if self.head.next is None:
                print("Only one node in the linklist!")
                try:
                    del self.head
                    gc.collect()
                    print("The only node is deleted!")
                    return
                except Exception as e:
                    print(e)

            temp = self.head
            while temp.next is not None:
                temp = temp.next

            try:
                temp.prev.next = None
                temp.prev = None
                del temp
                gc.collect()
                print("Node deleted from end of the linklist!")
                return
            except Exception as e:
                print(e)

        print("Linklist is empty!")

    def delete_node_by_value(self, value):
        flag = False
        if self.head.value == value:
            temp = self.head
            self.head = self.head.next
            try:
                del temp
                gc.collect()
                print("Node Deleted!")
                return
            except Exception as e:
                print(e)
        
        if self.head:
            temp = self.head
            while temp.next is not None:
                if temp.value == value:
                    flag = True
                    break
                temp = temp.next

            # last node check.
            if temp.value == value:
                temp.prev.next = None
                temp.prev = None
                try:
                    del temp
                    gc.collect()
                    print("Node Deleted!")
                    return
                except Exception as e:
                    print(e)

            if flag:
                print("entering flag clause")
                temp.next.prev = temp.prev
                temp.prev.next = temp.next
                try:
                    del temp
                    gc.collect()
                    print("Node deleted!")
                    return
                except Exception as e:
                    print(e)
            
            print(f"{value} not present in linklist!")
            return
        
        print("linklist is empty!")

    def delete_node_by_position(self, position):
        ll_size = self.ll_size()
        if ll_size < position - 1:
            print(f"{position} not present in the linklist. Current linklist size: {ll_size}")
            return
        
        temp = self.head
        for _ in range(1, position):
            temp = temp.next

        if temp.next is None:
            temp.prev.next = None
            temp.prev = None
            try:
                del temp
                gc.collect()
                print("Node deleted!")
                return
            except Exception as e:
                print(e)

        temp.next.prev = temp.prev
        temp.prev.next = temp.next
        try:
            del temp
            gc.collect()
            print("Node deleted!")
        except Exception as e:
            print(e)

    def search_node_by_value(self, value):
        flag = False
        position = 1
        if self.head.next is None:
            if self.head.value == value:
                print(f"Value found at position: {position}")
                return
        else:
            temp = self. head
            while temp.next is not None:
                if temp.value == value:
                    flag = True
                    break
                
                position += 1
                temp = temp.next

            if flag:
                print(f"node found at position: {position}")
                return
            print(f"Node with value {value} not found!")
            return
        print("Linklist is empty")

    def return_node_value_by_position(self, position):
        ll_size = self.ll_size()
        if position > ll_size or ll_size <= 0:
            print(f"given position {position} > than linklist size {ll_size}")
            return
        
        temp = self.head
        for _ in range(1, position):
            temp = temp.next

        print(f"Value at position {position} is {temp.value}")


    def displaY_ll(self):
        if self.head.next is None:
            print(f"Only one node in linklist: {self.head.value}")
        if self.head:
            temp = self.head
            while temp.next is not None:
                print(f"{temp.value} ==>", end=" ")
                temp = temp.next

            print(temp.value)
        else:
            print("linklist is empty!")

if __name__ == "__main__":
    print("Initializing Linklist: ")
    linklist = DoublyLL(5)
    linklist.displaY_ll()

    print("Adding Elements to beginning of the linklist: ")
    linklist.add_node_at_beginning(10)
    linklist.add_node_at_beginning(40)
    linklist.displaY_ll()

    print("Adding node at end: ")
    linklist.add_node_at_end(100)
    linklist.add_node_at_end(200)
    linklist.displaY_ll()

    print("Adding node at specific position: ")
    linklist.add_node_at_position(3, 50)
    linklist.add_node_at_position(20, 1000)
    linklist.displaY_ll()
    
    print("deleting node from beginning:")
    linklist.delete_node_from_beginning()
    linklist.displaY_ll()

    print("deleting node from end: ")
    linklist.delete_node_from_end()
    linklist.displaY_ll()

    print("deleting node at position: ")
    linklist.delete_node_by_position(3)
    linklist.displaY_ll()

    print("testing invalid delete position: ")
    linklist.delete_node_by_position(1000)
    linklist.displaY_ll()

    print("delete by value: ")
    linklist.delete_node_by_value(200)
    linklist.displaY_ll()

    print("get node value by position")
    linklist.return_node_value_by_position(2)
    linklist.displaY_ll()

    print("testing invalid position retrieval: ")
    linklist.return_node_value_by_position(7)
    linklist.displaY_ll()

    print("checking if node present with value: ")
    linklist.search_node_by_value(50)

    print("checking if invalid node value is returned: ")
    linklist.search_node_by_value(10000)
