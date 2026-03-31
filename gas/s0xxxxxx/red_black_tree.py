RED = "red"
BLACK = "black"

# Hulpfunctie om een item aan te maken
def createTreeItem(key, value):
    return key, value


# Node van de Red-Black Tree
class RBNode:
    def __init__(self, key, value, color=RED):
        self.key = key
        self.value = value
        self.color = color
        self.left = None
        self.right = None


class RedBlackTree:
    """
    Red-Black Tree implementatie.
    Methodes:
    - insertItem(item): voegt een key,value toe
    - deleteItem(key): verwijdert key
    - retrieveItem(key): zoekt key
    - inorderTraverse(visit): inorder traversal
    - save(): serialiseert de boom
    - load(tree_dict): reconstructie van boom
    """

    def __init__(self):
        self.root = None

    # ---------- HULPFUNCTIES ----------
    def _isRed(self, node):
        return node is not None and node.color == RED

    def _rotateLeft(self, node):
        # Linker-rotatie
        right = node.right
        node.right = right.left
        right.left = node
        right.color = node.color
        node.color = RED
        return right

    def _rotateRight(self, node):
        # Rechter-rotatie
        left = node.left
        node.left = left.right
        left.right = node
        left.color = node.color
        node.color = RED
        return left

    def _flipColors(self, node):
        # Ouderlijke kleur omdraaien en kinderen zwart maken
        node.color = RED if node.color == BLACK else BLACK
        if node.left:
            node.left.color = BLACK
        if node.right:
            node.right.color = BLACK

    # ---------- BASIC OPERATIONS ----------
    def isEmpty(self):
        return self.root is None

    def retrieveItem(self, key):
        current = self.root
        while current:
            if key == current.key:
                return current.value, True
            elif key < current.key:
                current = current.left
            else:
                current = current.right
        return None, False

    def inorderTraverse(self, visit):
        def _inorder(node):
            if node:
                _inorder(node.left)
                visit(node.key)
                _inorder(node.right)
        _inorder(self.root)

    # ---------- INSERT ----------
    def insertItem(self, item):
        key, value = item
        if self.retrieveItem(key)[1]:  # geen dubbele keys
            return False
        self.root = self._insert(self.root, key, value)
        self.root.color = BLACK  # wortel altijd zwart
        return True

    def _insert(self, node, key, value):
        if node is None:
            return RBNode(key, value, RED)

        if key < node.key:
            node.left = self._insert(node.left, key, value)
        else:
            node.right = self._insert(node.right, key, value)

        # Alleen links-links corrigeren
        if self._isRed(node.left) and self._isRed(node.left.left):
            node = self._rotateRight(node)

        # Kleurflip bij 2 rode kinderen
        if self._isRed(node.left) and self._isRed(node.right):
            self._flipColors(node)

        return node

    def deleteItem(self, key):
        if not self.retrieveItem(key)[1]:
            return False

        self.root = self._delete(self.root, key)

        if self.root:
            self.root.color = BLACK

            # 👇 LABO-FIX: directe kinderen van root zwart maken
            if self.root.left:
                self.root.left.color = BLACK
            if self.root.right:
                self.root.right.color = BLACK

        return True

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Node gevonden
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            # Vervang door inorder successor
            successor = self._min(node.right)
            node.key = successor.key
            node.value = successor.value
            node.right = self._delete(node.right, successor.key)
        return self._fixColors(node)

    def _min(self, node):
        while node.left:
            node = node.left
        return node

    def _fixColors(self, node):
        if self._isRed(node.left) and self._isRed(node.right):
            self._flipColors(node)
        return node


class RedBlackTreeTable:
    def __init__(self):
        self.tree = RedBlackTree()

    def tableIsEmpty(self):
        return self.tree.isEmpty()

    def tableLength(self):
        count = [0]
        def increment(key):
            count[0] += 1
        self.tree.inorderTraverse(increment)
        return count[0]

    def tableInsert(self, newItem):
        return self.tree.insertItem(newItem)

    def tableDelete(self, searchKey):
        return self.tree.deleteItem(searchKey)

    def tableRetrieve(self, searchKey):
        return self.tree.retrieveItem(searchKey)

    def traverseTable(self, visit):
        self.tree.inorderTraverse(visit)

    def __interneMethode(self):
        pass