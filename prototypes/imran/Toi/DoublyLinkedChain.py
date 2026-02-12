class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None

class LinkedChain:
    def __init__(self):
        self.head = None
        self.length = 0

    def isEmpty(self):
        return self.length == 0

    def getLength(self):
        return self.length

    def retrieve(self, index):
        if index <= 0 or index > self.length:
            return [False, False]
        current = self.head.next  # Eerste echte item is op index 1
        for _ in range(index - 1):
            current = current.next
        return [current.value, True]

    def insert(self, index, value):
        if index <= 0 or index > self.length + 1:
            return False
        new_node = Node(value)
        if self.length == 0:  # Eerste element
            self.head = Node(None)  # Placeholder
            self.head.next = new_node
            self.head.prev = new_node
            new_node.next = self.head
            new_node.prev = self.head
        elif index == 1:  # Invoegen als eerste item
            last = self.head.prev
            new_node.next = self.head.next
            new_node.prev = self.head
            self.head.next.prev = new_node
            self.head.next = new_node
        else:  # Invoegen elders
            current = self.head.next
            for _ in range(index - 2):
                current = current.next
            new_node.next = current.next
            new_node.prev = current
            current.next.prev = new_node
            current.next = new_node
        self.length += 1
        return True

    def delete(self, index):
        if index <= 0 or index > self.length:
            return False
        if self.length == 1:  # Laatste element verwijderen
            self.head = None
        elif index == 1:  # Eerste item verwijderen
            last = self.head.prev
            self.head.next = self.head.next.next
            self.head.next.prev = self.head
            last.next = self.head.next
        else:  # Ander element verwijderen
            current = self.head.next
            for _ in range(index - 2):
                current = current.next
            current.next = current.next.next
            current.next.prev = current
        self.length -= 1
        return True

    def save(self):
        result = []
        if self.length == 0:
            return result
        current = self.head.next
        for _ in range(self.length):
            result.append(current.value)
            current = current.next
        return result

    def load(self, values):
        self.head = None
        self.length = 0
        for value in reversed(values):
            self.insert(1, value)