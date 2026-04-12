class MyQueue:
    def __init__(self):
        self.data = []

    def isEmpty(self):
        return len(self.data) == 0

    def getFront(self):
        if not self.isEmpty():
            return (self.data[-1], True)
        return (None, False)

    def dequeue(self):
        if not self.isEmpty():
            return (self.data.pop(), True)
        return (None, False)

    def enqueue(self, item):
        self.data.insert(0, item)
        return True
