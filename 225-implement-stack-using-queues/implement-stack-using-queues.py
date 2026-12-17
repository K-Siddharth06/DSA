class MyStack(object):
    def __init__(self):
        self.queue = []
        self.head = 0

    def push(self, x):
        queue = self.queue
        queue.append(x)
        for i in range(len(queue) - self.head - 1):
            queue.append(queue[self.head])
            self.head += 1

    def pop(self):
        x = self.queue[self.head]
        self.head += 1
        return x

    def top(self):
        return self.queue[self.head]

    def empty(self):
        return self.head == len(self.queue)