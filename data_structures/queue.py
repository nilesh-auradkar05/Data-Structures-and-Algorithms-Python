class Queue:
    def __init__(self, input_lst: None|list):
        if input_lst:
            self.queue = input_lst
        else:
            self.queue = list()
        
        self.front = 0
        self.rear = -1

    def queue_push_front(self, element):
        self.queue.insert(self.front, element)
        self.front = 0

    def queue_push_rear(self):
        queue_size = len(self.queue)
        if queue_size >= 1:
            item = self.queue.pop()
            print(f"{item} popped from queue")
            print(f"length of queue after poping {item} is {len(self.queue)}")
        else:
            print("Queue is Empty!")
    
    def queue_push_at_position(self, position, element):
        ...        
