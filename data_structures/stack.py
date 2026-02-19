class Stack:
    def __init__(self, input_lst: None|list):
        if input_lst:
            self.stack = input_lst
        else:
            self.stack = list()

    def push(self, element):
        try:
            self.stack.append(element)
            print(f"{element} pushed to stack!")
        except Exception as e:
            print(e)

    def pop(self):
        lst_size = len(self.stack)
        try:
            if lst_size > 1:
                item = self.stack.pop()
                print(f"{item} popped!")
            else:
                print("list is empty!")
        except Exception as e:
            print(e)

    def stack_size(self):
        print(len(self.stack))
    
    def display_stack(self):
        print(f"{self.stack}")
    
if __name__ == "__main__":
    input_lst = [1, 2, 3, 4, 5]
    stack = Stack(input_lst=input_lst)
    stack.display_stack()

    stack.push(10)
    stack.stack_size()
    stack.display_stack()
    
    stack.push(15)
    stack.stack_size()
    stack.display_stack()
    
    stack.push(29)
    stack.stack_size()
    stack.display_stack()
    
    stack.pop()
    stack.stack_size()
    stack.display_stack()
    
    stack.pop()
    stack.stack_size()
    stack.display_stack()
