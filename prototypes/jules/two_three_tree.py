def createTreeItem(key, value):
    return {"key": key, "value": value}

class Node23:
    def __init__(self, items=None, children=None):
        # items bevat dicts met key en value
        self.items = items if items else []
        # children bevat de kindnodes
        self.children = children if children else []

    # controleer of dit een bladnode is
    def isLeaf(self):
        return len(self.children) == 0

class TwoThreeTree:
    def __init__(self):
        self.root = None  # start met lege boom

    # helper om key uit item te halen
    def __getKey(self, item):
        return item["key"]

    # controleer of de boom leeg is
    def isEmpty(self):
        return self.root is None

    # zoek een item op basis van key
    def retrieveItem(self, key):
        cur = self.root
        while cur:
            # controleer items in huidige node
            for it in cur.items:
                if self.__getKey(it) == key:  # key gevonden
                    return it["value"], True
            if cur.isLeaf():  # key niet gevonden in blad
                return None, False
            # bepaal welk kind we moeten doorzoeken
            if key < self.__getKey(cur.items[0]):
                cur = cur.children[0]
            elif len(cur.items) == 1 or key < self.__getKey(cur.items[1]):
                cur = cur.children[1]
            else:
                cur = cur.children[2]
        return None, False

    # voeg een nieuw item toe (key mag nog niet bestaan)
    def insertItem(self, item):
        if self.root is None:  # lege boom -> nieuw item wordt root
            self.root = Node23([item])
            return True

        path = []  # houd het pad bij voor later herstructureren
        cur = self.root
        k = self.__getKey(item)

        while True:
            # controleer of key al bestaat
            for it in cur.items:
                if self.__getKey(it) == k:
                    return False
            if cur.isLeaf():  # bij blad stoppen we
                break
            # bepaal index van kind waar we verder gaan
            if k < self.__getKey(cur.items[0]):
                idx = 0  # links
            elif len(cur.items) == 1 or k < self.__getKey(cur.items[1]):
                idx = 1  # midden
            else:
                idx = 2  # rechts
            path.append((cur, idx))
            cur = cur.children[idx]

        # voeg item toe in leaf en sorteer
        cur.items.append(item)
        cur.items.sort(key=self.__getKey)

        # splitsen van node als er 3 items in zitten
        while len(cur.items) == 3:
            a, b, c = cur.items
            left = Node23([a])    #             b
            right = Node23([c])   #  a b c => a   c

            # als node geen blad is, verdeel kinderen
            if not cur.isLeaf():
                left.children = cur.children[:2]
                right.children = cur.children[2:]

            if not path:  # nieuwe root maken als huidige root vol is
                self.root = Node23([b], [left, right])
                return True

            # voeg middelste item toe aan ouder en herstructureer
            parent, idx = path.pop()
            parent.items.append(b) # b toev aan ouder node
            parent.items.sort(key=self.__getKey)
            parent.children.pop(idx) # pop b
            parent.children.insert(idx, left) # links moet links
            parent.children.insert(idx + 1, right)
            cur = parent
        return True

    # verwijder een item op basis van key
    def deleteItem(self, key):
        if self.root is None:  # lege boom -> niets te verwijderen
            return False
        deleted = False

        # zoek het kleinste item in een subtree (nodig voor inorder successor)
        def __min_item(node):
            while not node.isLeaf():
                node = node.children[0]
            return node.items[0]

        # los een lege node op na delete (underflow)
        def __fix_underflow(parent, idx):
            child = parent.children[idx]
            left = parent.children[idx - 1] if idx > 0 else None  # broertje if bestaat
            right = parent.children[idx + 1] if idx + 1 < len(parent.children) else None

            # case 'lenen' van linkerbroer (links heeft 2 items)
            if left and len(left.items) == 2:
                sep = parent.items[idx - 1] #value parent node
                parent.items[idx - 1] = left.items.pop() #ouder word rechtse van linker kind
                child.items.insert(0, sep) #rechtse kind is wat ouder was
                if not left.isLeaf():
                    child.children.insert(0, left.children.pop())
                return

            # case 'lenen' van rechterbroer (rechts heeft 2 items)
            if right and len(right.items) == 2:
                sep = parent.items[idx]
                parent.items[idx] = right.items.pop(0)
                child.items.append(sep)
                if not right.isLeaf():
                    child.children.append(right.children.pop(0))
                return

            # samenvoegen met linkerbroer
            if left:
                sep = parent.items.pop(idx - 1) # value van ouder
                left.items.append(sep) # voeg links toe
                left.items.extend(child.items)
                if not child.isLeaf():
                    left.children.extend(child.children)
                parent.children.pop(idx)
                return

            # samenvoegen met rechterbroer
            if right:
                sep = parent.items.pop(idx)
                child.items.append(sep)
                child.items.extend(right.items)
                if not right.isLeaf():
                    child.children.extend(right.children)
                parent.children.pop(idx + 1)
                return

        # recursieve delete-functie
        def __delete_rec(node, key):
            nonlocal deleted
            # zoek key in huidige node
            for i, it in enumerate(node.items): # enumerate is zoals de .items() bij dicts
                if self.__getKey(it) == key:
                    deleted = True
                    if node.isLeaf():  # blad -> gewoon verwijderen
                        node.items.pop(i)
                        return
                    # niet-blad -> vervang door successor
                    succ = __min_item(node.children[i + 1])
                    node.items[i] = succ # zet succ op nieuwe plek
                    __delete_rec(node.children[i + 1], self.__getKey(succ)) # delete oude succ
                    if len(node.children[i + 1].items) == 0: # check of oude succ nu leeg is
                        __fix_underflow(node, i + 1)
                    return

            # key niet in huidige node -> bepaal welk kind key bevat
            if node.isLeaf():
                return
            if key < self.__getKey(node.items[0]):
                idx = 0
            elif len(node.items) == 1 or key < self.__getKey(node.items[1]):
                idx = 1
            else:
                idx = 2

            __delete_rec(node.children[idx], key) # ga dat kind del
            if len(node.children[idx].items) == 0:
                __fix_underflow(node, idx)

        __delete_rec(self.root, key)

        # root kan leeg worden -> vervang door enige kind
        if self.root and len(self.root.items) == 0:
            self.root = self.root.children[0] if not self.root.isLeaf() else None

        return deleted

    # inorder traverse: links - item - rechts
    def inorderTraverse(self, visit):
        def __rec(node):
            if node is None:
                return
            if node.isLeaf():
                for it in node.items:
                    visit(it["value"])
                return
            __rec(node.children[0])
            visit(node.items[0]["value"])
            __rec(node.children[1])
            if len(node.items) == 2:
                visit(node.items[1]["value"])
                __rec(node.children[2])
        __rec(self.root)

class TwoThreeTreeTable:
    def __init__(self):
        self._tree = TwoThreeTree()

    def tableIsEmpty(self):
        return self._tree.isEmpty()

    def tableLength(self):
        count = [0]
        def visitor(item):
            count[0] += 1
        self._tree.inorderTraverse(visitor)
        return count[0]

    def tableInsert(self, newItem):
        return self._tree.insertItem(createTreeItem(newItem.key, newItem))

    def tableDelete(self, searchKey):
        return self._tree.deleteItem(searchKey)

    def tableRetrieve(self, searchKey):
        return self._tree.retrieveItem(searchKey)

    def traverseTable(self, visit):
        self._tree.inorderTraverse(visit)
