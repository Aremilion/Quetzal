"""
BinarySearchTree
naam:bst
inputparameters: key,value via createTreeItem
outputparameters: gevonden waarde(n)+boomstructuur via save

Precondities:
keys vergelijkbaar via <,>,==
searchTreeInsert/searchTreeRetrieve/searchTreeDelete enkel gebruiken met bestaande keys of items

Postcondities:
searchTreeInsert: item wordt op correcte BST-positie geplaatst
searchTreeRetrieve: (value,True) als key aanwezig, anders (None,False)
searchTreeDelete: verwijdert item met key indien aanwezig, True indien verwijderd
inorderTraverse: roept f(value) aan in oplopende volgorde van keys
save: geeft boomvoorstelling als dictionary (keys)
load: herbouwt de boom vanuit dictionary
"""

class TreeItem:
    def __init__(self,key,value):
        self.key=key
        self.value=value

class Node:
    def __init__(node,itemObj):
        node.element=itemObj  #een object, kan dus met meerdere dingen
        node.left=None
        node.right=None

class BST:
    def __init__(tree):
        tree.root=None

    def isEmpty(tree):
        return tree.root is None

    def searchTreeInsert(tree,itemObj):
        if tree.root is None:
            tree.root=Node(itemObj)
            return True
        currentNode=tree.root  #lege boom-> dit is root
        while True:
            if itemObj.key==currentNode.element.key:
                return False
            if itemObj.key<currentNode.element.key: #key< huidige key -> ga nr links
                if currentNode.left is None: #geen linker kind meer-> insert
                    currentNode.left=Node(itemObj)
                    return True
                currentNode=currentNode.left
            else: #key > huidige key -> ga nr rechts
                if currentNode.right is None:
                    currentNode.right=Node(itemObj)
                    return True
                currentNode=currentNode.right

    def searchTreeRetrieve(tree,key):
        currentNode=tree.root
        while currentNode is not None: #zolang we in de boom zitten
            if key==currentNode.element.key:
                return (currentNode.element.value,True)
            if key<currentNode.element.key: #ga nr links als de key kleiner is
                currentNode=currentNode.left
            else:
                currentNode=currentNode.right
        return (None,False)

    def findMinimumNode(tree,node):
        while node.left is not None: #zoalng er een linker node bestaat-> er is een kleiner element
            node=node.left
        return node

    def deleteNode(tree,node,key):
        if node is None:
            return None
        if key<node.element.key:
            node.left=tree.deleteNode(node.left,key)  #recursie baby
        elif key>node.element.key:
            node.right=tree.deleteNode(node.right,key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            replacement=tree.findMinimumNode(node.right) #geef de successor
            node.element=replacement.element
            node.right=tree.deleteNode(node.right,replacement.element.key) #delete de oude plek van de successor
        return node

    def searchTreeDelete(tree,key):
        exists=tree.searchTreeRetrieve(key)[1]
        if not exists:
            return False
        tree.root=tree.deleteNode(tree.root,key) #vw de hele boom
        return True

    def inorderTraverse(tree,visit): #links-midden-rechts
        def traverse(node):
            if node is None:
                return
            traverse(node.left) #ga nr links zoalng het er is
            visit(node.element.value) #dan midden
            traverse(node.right) #dan rechts
        traverse(tree.root)  #nu heb je alles van klein nr groot

    def save(tree):  #de dubbele def geeft makkelijke recursie
        def convert(node):
            if node is None:
                return None
            result={'root':node.element.key} #start met root(de huidige knoop) natuurlijk
            left=convert(node.left) #doe dan alles vr het linker kind(van die knoop)
            right=convert(node.right) #dan alles vr het rechterkind
            if left is not None or right is not None:
                result['children']=[left,right]  #voeg kinderen toe als zij ze hebben(anders None)
            return result
        return convert(tree.root)

    def load(tree,data):
        def rebuild(d):
            if d is None:
                return None
            itemObj=TreeItem(d['root'],d['root']) #2 lijsten,links en rechts
            node=Node(itemObj)
            if 'children' in d:
                node.left=rebuild(d['children'][0]) #vul linker lijst
                node.right=rebuild(d['children'][1])
            return node
        tree.root=rebuild(data)

def createTreeItem(key,value):
    return TreeItem(key,value)
