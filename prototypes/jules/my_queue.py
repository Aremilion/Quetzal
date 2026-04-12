class MyQueue:
    def __init__(self):
        self.arr = []

    def isEmpty(self):
        return len(self.arr) == 0

    def enqueue(self, item):
        self.arr.insert(0, item)
        return True

    def dequeue(self):
        if self.isEmpty():
            return (None, False)
        item = self.arr.pop()
        return (item, True)

    def getFront(self):
        if self.isEmpty():
            return (None, False)
        return (self.arr[-1], True)
