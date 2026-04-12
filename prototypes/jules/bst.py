class TreeItem:
    def __init__(self, key, value):
        self.key = key
        self.value = value

class Node:
    def __init__(self, itemObj):
        self.element = itemObj
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def isEmpty(self):
        return self.root is None

    def searchTreeInsert(self, itemObj):
        if self.root is None:
            self.root = Node(itemObj)
            return True
        currentNode = self.root
        while True:
            if itemObj.key == currentNode.element.key:
                return False
            if itemObj.key < currentNode.element.key:
                if currentNode.left is None:
                    currentNode.left = Node(itemObj)
                    return True
                currentNode = currentNode.left
            else:
                if currentNode.right is None:
                    currentNode.right = Node(itemObj)
                    return True
                currentNode = currentNode.right

    def searchTreeRetrieve(self, key):
        currentNode = self.root
        while currentNode is not None:
            if key == currentNode.element.key:
                return (currentNode.element.value, True)
            if key < currentNode.element.key:
                currentNode = currentNode.left
            else:
                currentNode = currentNode.right
        return (None, False)

    def __findMinimumNode(self, node):
        while node.left is not None:
            node = node.left
        return node

    def __deleteNode(self, node, key):
        if node is None:
            return None
        if key < node.element.key:
            node.left = self.__deleteNode(node.left, key)
        elif key > node.element.key:
            node.right = self.__deleteNode(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            replacement = self.__findMinimumNode(node.right)
            node.element = replacement.element
            node.right = self.__deleteNode(node.right, replacement.element.key)
        return node

    def searchTreeDelete(self, key):
        exists = self.searchTreeRetrieve(key)[1]
        if not exists:
            return False
        self.root = self.__deleteNode(self.root, key)
        return True

    def inorderTraverse(self, visit):
        def __traverse(node):
            if node is None:
                return
            __traverse(node.left)
            visit(node.element.value)
            __traverse(node.right)
        __traverse(self.root)

def createTreeItem(key, value):
    return TreeItem(key, value)

class BSTTable:
    def __init__(self):
        self._bst = BST()

    def tableIsEmpty(self):
        return self._bst.isEmpty()

    def tableLength(self):
        count = [0]
        def visitor(item):
            count[0] += 1
        self._bst.inorderTraverse(visitor)
        return count[0]

    def tableInsert(self, newItem):
        return self._bst.searchTreeInsert(createTreeItem(newItem.key, newItem))

    def tableDelete(self, searchKey):
        return self._bst.searchTreeDelete(searchKey)

    def tableRetrieve(self, searchKey):
        return self._bst.searchTreeRetrieve(searchKey)

    def traverseTable(self, visit):
        self._bst.inorderTraverse(visit)
