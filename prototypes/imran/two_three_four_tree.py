def createTreeItem(key, val):
    return (key, val)


class TwoThreeFourTree:
    def __init__(self):
        self._tree = TwoThreeFourTreeImplementation()
        self._size = 0

    def isEmpty(self):
        return self._tree.isEmpty()

    def insertItem(self, new_item):
        success = self._tree.insertItem(new_item)
        if success:
            self._size += 1
        return success

    def deleteItem(self, search_key):
        success = self._tree.deleteItem(search_key)
        if success:
            self._size -= 1
        return success

    def retrieveItem(self, search_key):
        return self._tree.retrieveItem(search_key)

    def inorderTraverse(self, visit):
        if not self.isEmpty():
            self._tree.inorderTraverse(visit)

    def _save(self):
        return self._tree.save()

    def _load(self, tree_dict):
        return self._tree.load(tree_dict)


class TwoThreeFourTreeImplementation:
    def __init__(self):
        self.root = None

    def isEmpty(self):
        return self.root is None

    def insertItem(self, item):
        if self.isEmpty():
            self.root = Node_234()
            self.root.keys.append(item)
            return True

        current = self.root

        if len(current.keys) == 3:
            self.divide(current)
            current = self.root

        while current.children:
            i = 0
            while i < len(current.keys) and item[0] > current.keys[i][0]:
                i += 1

            child = current.children[i]
            if len(child.keys) == 3:
                self.divide(child)
                if i < len(current.keys) and item[0] > current.keys[i][0]:
                    i += 1

            current = current.children[i]

        i = 0
        while i < len(current.keys) and item[0] > current.keys[i][0]:
            i += 1
        current.keys.insert(i, item)
        return True

    def divide(self, node):
        mid_key = node.keys[1]

        left = Node_234()
        right = Node_234()
        left.keys = [node.keys[0]]
        right.keys = [node.keys[2]]

        if node.children:
            left.children = node.children[:2]
            right.children = node.children[2:]
            for child in left.children:
                if child:
                    child.parent = left
            for child in right.children:
                if child:
                    child.parent = right

        parent = node.parent
        if parent is None:
            self.root = Node_234()
            self.root.keys.append(mid_key)
            self.root.children = [left, right]
            left.parent = self.root
            right.parent = self.root
        else:
            i = 0
            while i < len(parent.keys) and mid_key[0] > parent.keys[i][0]:
                i += 1
            parent.keys.insert(i, mid_key)

            child_i = parent.children.index(node)
            parent.children[child_i] = left
            parent.children.insert(child_i + 1, right)
            left.parent = parent
            right.parent = parent

            if len(parent.keys) == 3:
                self.divide(parent)

    def retrieveItem(self, key):
        if self.isEmpty():
            return [None, False]

        current = self.root
        while current:
            for i, (k, v) in enumerate(current.keys):
                if key == k:
                    return [v, True]
                elif key < k:
                    break

            if not current.children:
                break

            i = 0
            while i < len(current.keys) and key > current.keys[i][0]:
                i += 1
            current = current.children[i]

        return [None, False]

    def inorderTraverse(self, visit):
        if not self.isEmpty():
            self.root._inorder(visit)

    def save(self):
        if self.isEmpty():
            return {}
        return self.root.save()

    def load(self, tree_dict):
        if not tree_dict or 'root' not in tree_dict:
            self.root = None
            return

        self.root = Node_234()
        self.root.load(tree_dict)

    def deleteItem(self, key):
        if self.isEmpty():
            return False

        found = self.retrieveItem(key)
        if not found[1]:
            return False

        node_and_i = self._locate(key)
        if node_and_i[0] is None:
            return False

        node, key_i = node_and_i

        if node.children:
            succ_node, succ_i = self._successor(node, key_i)
            node.keys[key_i], succ_node.keys[succ_i] = succ_node.keys[succ_i], node.keys[key_i]
            node_to_delete_from = succ_node
            delete_key = succ_i
        else:
            node_to_delete_from = node
            delete_key = key_i

        node_to_delete_from.keys.pop(delete_key)

        if self.root and len(self.root.keys) == 0 and len(self.root.children) == 1:
            self.root = self.root.children[0]
            self.root.parent = None

        return True

    def _locate(self, key):
        current = self.root

        while current:
            if current != self.root and len(current.keys) == 1:
                current = self._adjust(current)

            for i, (k, _) in enumerate(current.keys):
                if key == k:
                    return current, i
                elif key < k:
                    break

            if not current.children:
                return None, -1

            i = 0
            while i < len(current.keys) and key > current.keys[i][0]:
                i += 1
            current = current.children[i]

        return None, -1

    def _successor(self, node, key_i):
        current = node.children[key_i + 1]

        while current.children:
            if len(current.keys) == 1:
                current = self._adjust(current)
            current = current.children[0]

        if len(current.keys) == 1:
            current = self._adjust(current)

        return current, 0

    def _adjust(self, node):
        parent = node.parent
        node_i = parent.children.index(node)

        if node_i > 0 and len(parent.children[node_i - 1].keys) > 1:
            left_sib = parent.children[node_i - 1]
            node.keys.insert(0, parent.keys[node_i - 1])
            parent.keys[node_i - 1] = left_sib.keys.pop()
            if left_sib.children:
                node.children.insert(0, left_sib.children.pop())
                if node.children[0]:
                    node.children[0].parent = node
            return node

        if node_i < len(parent.children) - 1 and len(parent.children[node_i + 1].keys) > 1:
            right_sib = parent.children[node_i + 1]
            node.keys.append(parent.keys[node_i])
            parent.keys[node_i] = right_sib.keys.pop(0)
            if right_sib.children:
                node.children.append(right_sib.children.pop(0))
                if node.children[-1]:
                    node.children[-1].parent = node
            return node

        if node_i > 0:
            left_sib = parent.children[node_i - 1]
            left_sib.keys.append(parent.keys.pop(node_i - 1))
            for key in node.keys:
                i = 0
                while i < len(left_sib.keys) and key[0] > left_sib.keys[i][0]:
                    i += 1
                left_sib.keys.insert(i, key)
            if node.children:
                left_sib.children.extend(node.children)
                for child in node.children:
                    if child:
                        child.parent = left_sib
            parent.children.pop(node_i)
            return left_sib

        if node_i < len(parent.children) - 1:
            right_sib = parent.children[node_i + 1]
            node.keys.append(parent.keys.pop(node_i))
            for key in right_sib.keys:
                i = 0
                while i < len(node.keys) and key[0] > node.keys[i][0]:
                    i += 1
                node.keys.insert(i, key)
            if right_sib.children:
                node.children.extend(right_sib.children)
                for child in right_sib.children:
                    if child:
                        child.parent = node
            parent.children.pop(node_i + 1)
            return node

        return node


class Node_234:
    def __init__(self):
        self.keys = []
        self.children = []
        self.parent = None

    def _inorder(self, func):
        i = 0
        for i in range(len(self.keys)):
            if i < len(self.children) and self.children[i]:
                self.children[i]._inorder(func)
            func(self.keys[i][1])
        if i + 1 < len(self.children) and self.children[i+1]:
            self.children[i+1]._inorder(func)
        elif not self.keys and self.children and self.children[0]:
            self.children[0]._inorder(func)

    def save(self):
        result = {'root': [k for k, _ in self.keys]}
        if self.children:
            children_list = []
            for child in self.children:
                if child:
                    children_list.append(child.save())
                else:
                    children_list.append(None)
            result['children'] = children_list
        return result

    def load(self, tree_dict):
        keys = tree_dict['root']
        self.keys = [(k, k) for k in keys]

        if 'children' in tree_dict:
            children = tree_dict['children']
            for child_dict in children:
                if child_dict:
                    child = Node_234()
                    child.parent = self
                    child.load(child_dict)
                    self.children.append(child)
                else:
                    self.children.append(None)


class TwoThreeFourTreeTable:
    def __init__(self):
        self._tree = TwoThreeFourTree()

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
