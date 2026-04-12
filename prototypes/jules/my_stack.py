class MyStack:
    def __init__(self):
        self.arr = []

    def isEmpty(self):
        return len(self.arr) == 0

    def push(self, item):
        self.arr.append(item)
        return True

    def pop(self):
        if self.isEmpty():
            return (None, False)
        item = self.arr.pop()
        return (item, True)

    def getTop(self):
        if self.isEmpty():
            return (None, False)
        return (self.arr[-1], True)
