class Node:
    def __init__(self, key, val):
        self.key = key
        self.value = val

def createTreeItem(key, val):
    return Node(key, val)

class BST:
    def __init__(self):
        self.root = None
        self.leftChild = None
        self.rightChild = None

    def isEmpty(self):
        return self.root is None

    def searchTreeInsert(self, treeItem):
        if self.isEmpty():
            self.root = treeItem
            return True

        if treeItem.key < self.root.key:
            if self.leftChild is None:
                self.leftChild = BST()
            return self.leftChild.searchTreeInsert(treeItem)

        if treeItem.key > self.root.key:
            if self.rightChild is None:
                self.rightChild = BST()
            return self.rightChild.searchTreeInsert(treeItem)

        return False

    def searchTreeRetrieve(self, key):
        if self.isEmpty():
            return (None, False)

        if key < self.root.key:
            if self.leftChild:
                return self.leftChild.searchTreeRetrieve(key)
            return (None, False)

        if key > self.root.key:
            if self.rightChild:
                return self.rightChild.searchTreeRetrieve(key)
            return (None, False)

        return (self.root.value, True)

    def inorderTraverse(self, visit_function):
        if self.isEmpty():
            return
        if self.leftChild:
            self.leftChild.inorderTraverse(visit_function)
        visit_function(self.root.value)
        if self.rightChild:
            self.rightChild.inorderTraverse(visit_function)

    def __successor(self):
        current = self.rightChild
        if current is None or current.isEmpty():
            return None
        while current.leftChild and not current.leftChild.isEmpty():
            current = current.leftChild
        return current

    def searchTreeDelete(self, key):
        if self.isEmpty():
            return False

        if key < self.root.key:
            if self.leftChild:
                return self.leftChild.searchTreeDelete(key)
            return False

        if key > self.root.key:
            if self.rightChild:
                return self.rightChild.searchTreeDelete(key)
            return False

        if (self.leftChild is None or self.leftChild.isEmpty()) and (
            self.rightChild is None or self.rightChild.isEmpty()
        ):
            self.root = None
            return True

        if self.leftChild is None or self.leftChild.isEmpty():
            temp = self.rightChild
            self.root = temp.root
            self.leftChild = temp.leftChild
            self.rightChild = temp.rightChild
            return True

        if self.rightChild is None or self.rightChild.isEmpty():
            temp = self.leftChild
            self.root = temp.root
            self.leftChild = temp.leftChild
            self.rightChild = temp.rightChild
            return True

        suc = self.__successor()
        self.root = suc.root
        self.rightChild.searchTreeDelete(suc.root.key)
        return True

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
