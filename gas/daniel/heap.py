class _Node:
    def __init__(self, item):
        self.item = item
        self.left = None
        self.right = None
        self.parent = None


class Heap:
    def __init__(self):
        self._root = None
        self._size = 0

    def heapIsEmpty(self):
        return self._root is None

    def heapInsert(self, item):
        new_node = _Node(item)
        self._size += 1
        if self._root is None:
            self._root = new_node
            return
        # Vind de juiste positie via het pad in binaire representatie
        parent = self._find_node(self._size // 2)
        if parent.left is None:
            parent.left = new_node
        else:
            parent.right = new_node
        new_node.parent = parent
        self._sift_up(new_node)

    def heapDelete(self):
        if self.heapIsEmpty():
            raise IndexError("Heap is empty")
        root_item = self._root.item
        last = self._find_node(self._size)
        self._root.item = last.item
        # Verwijder laatste knoop
        if last.parent:
            if last.parent.right == last:
                last.parent.right = None
            else:
                last.parent.left = None
        else:
            self._root = None
        self._size -= 1
        if not self.heapIsEmpty():
            self._sift_down(self._root)
        return root_item

    def inorderTraverse(self, visit):
        self._inorder(self._root, visit)

    def _inorder(self, node, visit):
        if node is None:
            return
        self._inorder(node.left, visit)
        visit(node.item)
        self._inorder(node.right, visit)

    def _find_node(self, index):
        # Navigeer naar knoop via binaire representatie van index
        path = []
        i = index
        while i > 1:
            path.append(i % 2)
            i //= 2
        node = self._root
        for go_right in reversed(path):
            if go_right:
                node = node.right
            else:
                node = node.left
        return node

    def _sift_up(self, node):
        if node.parent and node.item > node.parent.item:
            node.item, node.parent.item = node.parent.item, node.item
            self._sift_up(node.parent)

    def _sift_down(self, node):
        largest = node
        if node.left and node.left.item > largest.item:
            largest = node.left
        if node.right and node.right.item > largest.item:
            largest = node.right
        if largest != node:
            node.item, largest.item = largest.item, node.item
            self._sift_down(largest)


class HeapQueue:
    def __init__(self):
        self._heap = Heap()

    def isEmpty(self):
        return self._heap.heapIsEmpty()

    def enqueue(self, item):
        self._heap.heapInsert(item)

    def dequeue(self):
        return self._heap.heapDelete()

    def getFront(self):
        if self.isEmpty():
            raise IndexError("Queue is empty")
        return self._heap._root.item




