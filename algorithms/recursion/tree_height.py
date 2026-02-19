class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def add_to_tree_recursive(self, value):
        ...

    def print_tree(self):
        print(f"{self.value}->{self.left.value if self.left else 'None'}")
        print(f"{self.value}->{self.right.value if self.right else 'None'}")
        if self.left is not None:
            self.left.print_tree()
        if self.right is not None:
            self.right.print_tree()