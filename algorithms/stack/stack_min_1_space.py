# Problem: Given a stack, return the minimum element in the stack.

# Concept: Use 1 variable to store the min element.
# problem: when popped no way to revert to previous min element.
# solution: compute min value on the fly and store in stack and store actual value in variable.
# using formula 2*x - min. to recompute the min value use 2 * min_ele - stack_ele

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_ele = None

    def push(self, x):
        if len(self.stack) == 0:
            self.stack.append(x)
            self.min_ele = x
        else:
            if x < self.min_ele:
                self.stack.append(2 * x - self.min_ele)
                print(f"{x} < {self.min_ele}. Flag created, stack: {self.stack}")
                self.min_ele = x
                print(f"min_ele updated to: {self.min_ele}")
            else:
                self.stack.append(x)
                print(f"{x} >= {self.min_ele}. No flag created.")
                print(f"stack: {self.stack}")

    def pop(self):
        if len(self.stack) == 0:
            return -1

        if self.stack[-1] < self.min_ele:
            self.min_ele = 2 * self.min_ele - self.stack[-1]
            print(f"flag encountered, min_ele updated to: {self.min_ele}")

        print(f"popped: {self.stack.pop()}")
        print(f"Stack after pop: {self.stack}")

    def get_min(self):
        if len(self.stack) == 0:
            print("stack is empty!")
        else:
            print(f"min_ele: {self.min_ele}")

arr = list(map(int, input().split(" ")))
stack_op = MinStack()
print(f"Initial stack: {arr}")
print("="*20)
stack_op.push(arr[0])
stack_op.push(arr[1])
stack_op.push(arr[2])
stack_op.pop()
stack_op.push(arr[3])
stack_op.pop()
stack_op.get_min()
stack_op.pop()
stack_op.get_min()
stack_op.pop()
stack_op.get_min()
