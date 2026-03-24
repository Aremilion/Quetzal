class Node:
    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None
        self.parent = None


class Heap:
    def __init__(self, isMaxHeap=True):
        self.isMaxHeap = isMaxHeap
        self.root = None
        self.size = 0

    def heapIsEmpty(self):
        return self.root is None

    def heapInsert(self, newItem):
        newNode = Node(newItem)
        if self.heapIsEmpty():
            self.root = newNode
        else:
            parent = self.__getInsertPosition()
            newNode.parent = parent
            if parent.left is None:
                parent.left = newNode
            else:
                parent.right = newNode
        self.size += 1
        self.__siftUp(newNode)
        return True

    def heapDelete(self):
        if self.heapIsEmpty():
            return (None, False)
        rootItem = self.root.item
        lastNode = self.__getLastNode()
        if lastNode == self.root:
            self.root = None
            self.size -= 1
        else:
            self.root.item = lastNode.item
            if lastNode.parent.right == lastNode:
                lastNode.parent.right = None
            else:
                lastNode.parent.left = None
            self.size -= 1
            self.__siftDown(self.root)
        return (rootItem, True)

    def save(self):
        pass

    def load(self, dict):
        pass  #zowel save als load mogen niet gebruikt worden vr TOG dus die maak ik dan ook niet

    def __shouldSwap(self, parent, child):
        if self.isMaxHeap:
            return child.item > parent.item
        else:
            return child.item < parent.item

    def __siftUp(self, node):
        while node.parent is not None and self.__shouldSwap(node.parent, node):
            node.item, node.parent.item = node.parent.item, node.item
            node = node.parent

    def __siftDown(self, node):
        while True:
            target = node
            if node.left and self.__shouldSwap(target, node.left):
                target = node.left
            if node.right and self.__shouldSwap(target, node.right):
                target = node.right
            if target == node:
                break
            node.item, target.item = target.item, node.item
            node = target

    def __getInsertPosition(self):
        path = []
        n = self.size + 1
        while n > 1:
            path.append(n % 2)
            n //= 2
        path.reverse()
        node = self.root
        for bit in path[1:-1]:
            if bit == 0:
                node = node.left
            else:
                node = node.right
        return node

    def __getLastNode(self):
        path = []
        n = self.size
        while n > 1:
            path.append(n % 2)
            n //= 2
        path.reverse()
        node = self.root
        for bit in path[1:]:
            if bit == 0:
                node = node.left
            else:
                node = node.right
        return node


class HeapQueue:
    def __init__(self):
        self.heap = Heap(isMaxHeap=True)
        self.timestamp = 0

    def isEmpty(self):
        return self.heap.heapIsEmpty()

    def enqueue(self, newItem):
        self.heap.heapInsert((self.timestamp, newItem))
        self.timestamp += 1
        return True

    def dequeue(self):
        if self.isEmpty():
            return (None, False)
        result = self.heap.heapDelete()
        return (result[0][1], result[1])

    def getFront(self):
        if self.isEmpty():
            return None
        return self.heap.root.item[1]

    def save(self):
        pass

    def load(self, dict):
        pass
