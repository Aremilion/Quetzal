
class Node:
    def __init__(self, value):
        self.value = value
        self.prev = None
        self.next = None


class LinkedChain:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def isEmpty(self):
        return self.size == 0

    def getLength(self):
        return self.size

    def retrieve(self, index):
        if index < 1 or index > self.size:
            return (None, False)

        current = self.head
        for _ in range(index - 1):
            current = current.next

        return (current.value, True)

    def insert(self, index, value):
        if index < 1 or index > self.size + 1:
            return False

        new_node = Node(value)

        if self.size == 0:
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            new_node.prev = new_node

        elif index == 1:
            new_node.next = self.head
            new_node.prev = self.tail
            self.tail.next = new_node
            self.head.prev = new_node
            self.head = new_node

        elif index == self.size + 1:
            new_node.prev = self.tail
            new_node.next = self.head
            self.tail.next = new_node
            self.head.prev = new_node
            self.tail = new_node

        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next

            prev = current.prev
            prev.next = new_node
            new_node.prev = prev
            new_node.next = current
            current.prev = new_node

        self.size += 1
        return True

    def delete(self, index):
        if index < 1 or index > self.size:
            return False

        current = self.head
        for _ in range(index - 1):
            current = current.next

        if self.size == 1:
            self.head = None
            self.tail = None

        elif current == self.head:
            self.head = self.head.next
            self.head.prev = self.tail
            self.tail.next = self.head

        elif current == self.tail:
            self.tail = self.tail.prev
            self.tail.next = self.head
            self.head.prev = self.tail

        else:
            current.prev.next = current.next
            current.next.prev = current.prev

        self.size -= 1
        return True

    def save(self):
        result = []
        if self.isEmpty():
            return result

        current = self.head
        for _ in range(self.size):
            result.append(current.value)
            current = current.next

        return result

    def load(self, lst):
        self.head = None
        self.tail = None
        self.size = 0
        for value in lst:
            self.insert(self.size + 1, value)
