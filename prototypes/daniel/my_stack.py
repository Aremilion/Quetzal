class MyStack:
    def __init__(self):
        self.data = []

    def isEmpty(self):
        return len(self.data) == 0

    def push(self, item):
        self.data.append(item)
        return True

    def pop(self):
        if not self.isEmpty():
            return (self.data.pop(), True)
        return (None, False)

    def getTop(self):
        if not self.isEmpty():
            return (self.data[-1], True)
        return (None, False)
