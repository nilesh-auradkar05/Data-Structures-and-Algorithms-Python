# Problem: Given a stack, return the minimum element in the stack.

# Concept: Use stack of size n. store the min element in stack. delete from both arr and stack when pop called.

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, x):
        self.stack.append(x)
        if len(self.min_stack) == 0 or x <= self.min_stack[-1]:
            self.min_stack.append(x)

        print(f"pushed: {x}")
        print(f"stack: {self.stack}")
        print(f"min_stack: {self.min_stack}")

    def pop(self):
        if len(self.stack) == 0:
            return -1

        if self.stack[-1] == self.min_stack[-1]:
            popped_ele = self.min_stack.pop()
            print(f"popped from min_stack: {popped_ele}")
            print(f"min_stack: {self.min_stack}")

        popped_ele = self.stack.pop()
        print(f"popped from stack: {popped_ele}")
        print(f"stack: {self.stack}")

    def get_min(self):
        if len(self.min_stack) == 0:
            return -1
        return self.min_stack[-1]

arr = list(map(int, input().split(" ")))
stack_op = MinStack()
print(f"Initial stack: {arr}")
print("="*10)
stack_op.push(arr[0])
print(f"min_ele: {stack_op.get_min()}")
stack_op.push(arr[1])
print(f"min_ele: {stack_op.get_min()}")
stack_op.push(arr[2])
print(f"min_ele: {stack_op.get_min()}")
stack_op.push(arr[3])
print(f"min_ele: {stack_op.get_min()}")
stack_op.pop()
print(f"min_ele: {stack_op.get_min()}")
stack_op.push(arr[4])
print(f"min_ele: {stack_op.get_min()}")
stack_op.pop()
print(f"min_ele: {stack_op.get_min()}")
stack_op.pop()
print(f"min_ele: {stack_op.get_min()}")
