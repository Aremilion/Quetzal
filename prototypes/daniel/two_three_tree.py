def createTreeItem(key, val):
    return {"key": key, "value": val}

class Node:
    def __init__(self):
        self.items = []
        self.children = []

    def is_leaf(self):
        return len(self.children) == 0

class TwoThreeTree:
    def __init__(self):
        self.root = None

    def isEmpty(self):
        return self.root is None

    def retrieveItem(self, searchkey):
        node = self.root
        while node is not None:
            i = 0
            while i < len(node.items) and searchkey > node.items[i]["key"]:
                i += 1
            if i < len(node.items) and searchkey == node.items[i]["key"]:
                return node.items[i]["value"], True
            if node.is_leaf():
                return None, False
            node = node.children[i]
        return None, False

    def insertItem(self, item):
        if self.root is None:
            self.root = Node()
            self.root.items.append(item)
            return True
        result = self.__insert_rec(self.root, item)
        if result is not None:
            middle, left, right = result
            new_root = Node()
            new_root.items = [middle]
            new_root.children = [left, right]
            self.root = new_root
        return True

    def __insert_rec(self, node, item):
        if node.is_leaf():
            node.items.append(item)
            node.items.sort(key=lambda x: x["key"])
            if len(node.items) < 3:
                return None
            left = Node()
            right = Node()
            left.items = [node.items[0]]
            middle = node.items[1]
            right.items = [node.items[2]]
            return middle, left, right

        i = 0
        while i < len(node.items) and item["key"] > node.items[i]["key"]:
            i += 1
        result = self.__insert_rec(node.children[i], item)
        if result is None:
            return None
        middle, left_child, right_child = result
        node.items.insert(i, middle)
        node.children[i] = left_child
        node.children.insert(i + 1, right_child)
        if len(node.items) < 3:
            return None
        left = Node()
        right = Node()
        left.items = [node.items[0]]
        right.items = [node.items[2]]
        left.children = node.children[:2]
        right.children = node.children[2:]
        middle = node.items[1]
        return middle, left, right

    def inorderTraverse(self, visit):
        def rec(node):
            if node is None:
                return
            if node.is_leaf():
                for item in node.items:
                    visit(item["value"])
                return
            if len(node.items) == 1:
                rec(node.children[0])
                visit(node.items[0]["value"])
                rec(node.children[1])
                return
            rec(node.children[0])
            visit(node.items[0]["value"])
            rec(node.children[1])
            visit(node.items[1]["value"])
            rec(node.children[2])
        rec(self.root)

    def deleteItem(self, key):
        if self.root is None:
            return False
        deleted, self.root = self.__delete_rec(self.root, key)
        if self.root is not None and len(self.root.items) == 0:
            if self.root.children:
                self.root = self.root.children[0]
            else:
                self.root = None
        return deleted

    def __delete_rec(self, node, key):
        if node.is_leaf():
            for i in range(len(node.items)):
                if node.items[i]["key"] == key:
                    node.items.pop(i)
                    return True, node
            return False, node

        for i in range(len(node.items)):
            if node.items[i]["key"] == key:
                successor, new_child = self.__delete_min(node.children[i + 1])
                node.items[i] = successor
                node.children[i + 1] = new_child
                self.__fix_underflow(node, i + 1)
                return True, node

        i = 0
        while i < len(node.items) and key > node.items[i]["key"]:
            i += 1
        deleted, child = self.__delete_rec(node.children[i], key)
        node.children[i] = child
        self.__fix_underflow(node, i)
        return deleted, node

    def __delete_min(self, node):
        if node.is_leaf():
            item = node.items.pop(0)
            return item, node
        item, child = self.__delete_min(node.children[0])
        node.children[0] = child
        self.__fix_underflow(node, 0)
        return item, node

    def __borrow_from_left(self, parent, index):
        left = parent.children[index - 1]
        child = parent.children[index]
        child.items.insert(0, parent.items[index - 1])
        parent.items[index - 1] = left.items.pop()
        if left.children:
            child.children.insert(0, left.children.pop())

    def __borrow_from_right(self, parent, index):
        right = parent.children[index + 1]
        child = parent.children[index]
        child.items.append(parent.items[index])
        parent.items[index] = right.items.pop(0)
        if right.children:
            child.children.append(right.children.pop(0))

    def __merge_with_left(self, parent, index):
        left = parent.children[index - 1]
        child = parent.children[index]
        left.items.append(parent.items.pop(index - 1))
        left.items.extend(child.items)
        if child.children:
            left.children.extend(child.children)
        parent.children.pop(index)

    def __fix_underflow(self, parent, index):
        child = parent.children[index]
        if len(child.items) > 0:
            return
        if index > 0 and len(parent.children[index - 1].items) == 2:
            self.__borrow_from_left(parent, index)
            return
        if index < len(parent.children) - 1 and len(parent.children[index + 1].items) == 2:
            self.__borrow_from_right(parent, index)
            return
        if index > 0:
            self.__merge_with_left(parent, index)
        else:
            self.__merge_with_left(parent, index + 1)

class TwoThreeTreeTable:
    def __init__(self):
        self.tree = TwoThreeTree()

    def tableIsEmpty(self):
        return self.tree.isEmpty()

    def tableLength(self):
        count = [0]
        def increment(val):
            count[0] += 1
        self.tree.inorderTraverse(increment)
        return count[0]

    def tableInsert(self, newItem):
        return self.tree.insertItem(createTreeItem(newItem.key, newItem))

    def tableDelete(self, searchKey):
        return self.tree.deleteItem(searchKey)

    def tableRetrieve(self, searchKey):
        return self.tree.retrieveItem(searchKey)

    def traverseTable(self, visit):
        self.tree.inorderTraverse(visit)
