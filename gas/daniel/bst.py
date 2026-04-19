class BST:
    def __init__(self):
        self.root = None

    def searchTreeInsert(self, node):
        if self.isEmpty():
            self.root = node
            return True

        current = self.root
        while True:
            if node.key <= current.key:
                if not current.left_child:
                    current.left_child = node
                    node.parent = current
                    return True
                current = current.left_child
            if node.key > current.key:
                if not current.right_child:
                    current.right_child = node
                    node.parent = current
                    return True
                current = current.right_child

    def isEmpty(self):
        return self.root is None

    def searchTreeRetrieve(self, key):
        result = self.__getNodeAt(key)
        if result[1]:
            return [result[0].data, True]
        return [None, False]

    def __getNodeAt(self, key):
        if self.isEmpty():
            return [None, False]
        current = self.root
        while True:
            if key == current.key:
                return [current, True]
            elif key < current.key:
                if not current.left_child:
                    break
                current = current.left_child
            else:
                if not current.right_child:
                    break
                current = current.right_child
        return [None, False]

    def inorderTraverse(self, flag):
        if not self.isEmpty():
            self.root._inorder(flag)

    def __save(self):
        return self.root._save()

    def __load(self, tree):
        root = tree.get('root')
        if root:
            self.root = Node(tree['root'], tree['root'])
            self.root._load(tree)

    def searchTreeDelete(self, key):
        check = self.__getNodeAt(key)
        if check[1]:
            target = check[0]

            if not target.left_child and not target.right_child:
                if not target.parent:
                    self.root = None
                elif target._isLeftChild():
                    target.parent.left_child = None
                elif target._isRightChild():
                    target.parent.right_child = None

            elif target.left_child and not target.right_child:
                successor = target.left_child
                if not target.parent:
                    self.root = successor
                    successor.parent = None
                elif target._isLeftChild():
                    target.parent.left_child = successor
                    successor.parent = target.parent
                elif target._isRightChild():
                    target.parent.right_child = successor
                    successor.parent = target.parent

            elif target.right_child and not target.left_child:
                successor = target.right_child
                if not target.parent:
                    self.root = successor
                    successor.parent = None
                elif target._isLeftChild():
                    target.parent.left_child = successor
                    successor.parent = target.parent
                elif target._isRightChild():
                    target.parent.right_child = successor
                    successor.parent = target.parent

            else:
                successor = target._inOrderSuccessor()
                if successor._isLeftChild():
                    successor.parent.left_child = None
                elif successor._isRightChild():
                    successor.parent.right_child = None
                successor.left_child = target.left_child
                successor.left_child.parent = successor
                successor.right_child = target.right_child
                successor.right_child.parent = successor

                if not target.parent:
                    successor.parent = None
                    self.root = successor
                else:
                    if target._isLeftChild():
                        target.parent.left_child = successor
                        successor.parent = target.parent
                    elif target._isRightChild():
                        target.parent.right_child = successor
                        successor.parent = target.parent
            return True

        else:
            return False


class Node:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left_child = None
        self.right_child = None
        self.parent = None

    def _inorder(self, flag):
        if self.left_child:
            self.left_child._inorder(flag)
        if flag:
            print(self.data)
        if self.right_child:
            self.right_child._inorder(flag)



    def _inOrderSuccessor(self):
        if self.right_child:
            current = self.right_child
            while current.left_child:
                current = current.left_child
            return current

        current = self
        parent = self.parent
        while parent and current == parent.right_child:
            current = parent
            parent = parent.parent
        return parent

    def _isLeftChild(self):
        if not self.parent:
            return False
        return self.parent.left_child == self

    def _isRightChild(self):
        if not self.parent:
            return False
        return self.parent.right_child == self

    def _save(self):
        result = {'root': self.data}
        if self.left_child or self.right_child:
            children = [None, None]
            if self.left_child:
                children[0] = self.left_child._save()
            if self.right_child:
                children[1] = self.right_child._save()
            result['children'] = children
        return result

    def _load(self, tree):
        children = tree.get('children')
        if children:
            left_tree = children[0]
            right_tree = children[1]
            if left_tree and left_tree.get('root'):
                self.left_child = Node(left_tree['root'], left_tree['root'])
                self.left_child.parent = self
                self.left_child._load(left_tree)
            if right_tree and right_tree.get('root'):
                self.right_child = Node(right_tree['root'], right_tree['root'])
                self.right_child.parent = self
                self.right_child._load(right_tree)


def createTreeItem(key, data):
    return Node(key, data)


class BSTTable:
    def __init__(self):
        self._bst = BST()

    def tableInsert(self, newItem):
        node = createTreeItem(newItem.key, newItem)
        self._bst.searchTreeInsert(node)

    def tableDelete(self, searchKey):
        return self._bst.searchTreeDelete(searchKey)

    def tableRetrieve(self, searchKey):
        return self._bst.searchTreeRetrieve(searchKey)

    def tableIsEmpty(self):
        return self._bst.isEmpty()

    def _inorder(self):
        """Geeft alle objecten terug in volgorde van zoeksleutel."""
        result = []
        self.traverseTable(lambda item: result.append(item))
        return result

    def tableLength(self):
        count = [0]#lijst want anders werkt recursie ni deftig
        def teller(node):
            if node:
                count[0] += 1
                teller(node.left_child)
                teller(node.right_child)
        teller(self._bst.root)
        return count[0]

    def traverseTable(self, func):
        def traverse(node):
            if node:
                traverse(node.left_child)
                func(node.data)
                traverse(node.right_child)
        traverse(self._bst.root)

    def _tableGetFirst(self):
        """Geeft het item met de laagste zoeksleutel terug."""
        if self._bst.isEmpty():
            return [None, False]
        current = self._bst.root
        while current.left_child:
            current = current.left_child
        return [current.data, True]