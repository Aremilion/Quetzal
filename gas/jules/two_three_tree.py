#2-3 boom voor GAS-examen || Warre Beeckmans
"""
DISCLAIMER:
ChatGPT is gebruik geweest voor het opstellen van het grootste deel van de commentaar
Ook heb ik deze tool soms gebruikt ter verduidlijking van leerstof en ter vervollediging van
functies als ik zelf vast zat. Bij functies waar dit het geval is, staat dit vermeld.
"""

#--------------------------------------
#---------- CREATE TREE ITEM ----------
#--------------------------------------
def createTreeItem(key, val):
    """
    CONTRACT: createTreeItem(key, val)
    Input:
      - key: de searchkey (bv. int)
      - val: de value die je wil opslaan
    Werking:
      - Maakt een TreeItemType dat compatibel is met deze boom.
    Output:
      - TreeItemType (hier: dict met 'key' en 'value')
    Precondities:
      - key moet vergelijkbaar zijn met andere keys ( <, >, == )
    Postcondities:
      - Returned item bevat exact dezelfde key en value.
    """
    return {"key": key, "value": val}


#--------------------------------
#---------- NODE CLASS ----------
#--------------------------------
class Node:
    """
    CONTRACT: Node(items=None, children=None)
    Doel:
      - Interne datastructuur voor 2-3 boom.
    Attributen:
      - items: lijst van 1 of 2 TreeItems (gesorteerd op key)
      - children: [] als leaf, anders len(children) == len(items) + 1
    """

    #---------- INIT ----------
    def __init__(self, items=None, children=None):
        """
        Input:
          - items: lijst van TreeItems (of None)
          - children: lijst van kinderen (of None)
        Output:
          - een Node-object
        Precondities:
          - als items gegeven is: items moeten op key gesorteerd kunnen worden
          - als children gegeven is: structuur moet passen bij 2-3 boom regels
        Postcondities:
          - self.items en self.children zijn geïnitialiseerd
        """
        if items is not None:
            self.items = items
        else:
            self.items = []

        if children is not None:
            self.children = children
        else:
            self.children = []

    #---------- IS LEAF? ----------
    def isLeaf(self):
        """
        CONTRACT: isLeaf()
        Doel:
          - Zegt of deze node een blad (leaf) is.
        Output:
          - bool
        Postcondities:
          - True <=> node heeft geen kinderen
        """
        return len(self.children) == 0


#------------------------------------------
#---------- TWO THREE TREE CLASS ----------
#------------------------------------------
class TwoThreeTree:
    """
    ADT: TwoThreeTree (2-3 boom)

    Belangrijk:
      - Vergelijkingen gebeuren op de searchkey van een item.
      - Die searchkey haal je uit het item via getKey(item).
    """

    #---------- INIT ----------
    def __init__(self, key_func=None):
        """
        CONTRACT: __init__(key_func=None)
        Input:
          - key_func (optioneel): functie die uit een item de key haalt
            vb: key_func = lambda obj: obj.id
        Werking:
          - Maakt een lege 2-3 boom.
        Output:
          - TwoThreeTree object
        Postcondities:
          - self.root == None
        """
        self.root = None
        self.key_func = key_func

    #---------- GET KEY ----------
    def _getKey(self, item):
        """
        CONTRACT: getKey(item)
        Input:
          - item: TreeItemType (hier meestal {"key":..., "value":...})
        Werking:
          - Bepaalt welke waarde gebruikt wordt om te zoeken/ordenen.
        Output:
          - searchkey
        Precondities:
          - item heeft een key (of key_func kan key uit item halen)
        Postcondities:
          - Returned key is vergelijkbaar met andere keys
        """
        if self.key_func is None:
            return item["key"]
        return self.key_func(item)

    #---------- IS EMPTY? ----------
    def isEmpty(self):
        """
        CONTRACT: isEmpty()
        Output:
          - bool
        Postcondities:
          - True <=> boom bevat geen items (root is None)
        """
        return self.root is None

    #---------- RETRIEVE ----------
    def retrieveItem(self, searchKey):
        """
        CONTRACT: retrieveItem(searchKey)
        Input:
          - searchKey: key van het item dat je zoekt
        Werking:
          - Daalt af van root tot leaf (of tot gevonden)
          - In elke node:
            * vergelijk met item0 (en item1 indien aanwezig)
            * kies links/midden/rechts kind op basis van searchKey
        Output:
          - (value_or_None, success_bool)
        Precondities:
          - searchKey is vergelijkbaar met keys in de boom
        Postcondities:
          - boom wordt niet aangepast
        """
        cur = self.root

        #---------- AFDALEN TOT GELOKALISEERD ----------
        while cur is not None:
            #----- CHECK item 0 -----
            k0 = self.getKey(cur.items[0])
            if searchKey == k0:
                return cur.items[0]["value"], True

            #----- CHECK item 1 (als 3-node) -----
            if len(cur.items) == 2:
                k1 = self.getKey(cur.items[1])
                if searchKey == k1:
                    return cur.items[1]["value"], True

            #----- ALS LEAF EN NIET GEVONDEN: STOP -----
            if cur.isLeaf():
                return None, False

            #----- KIES JUISTE KIND (links/midden/rechts) -----
            if searchKey < k0:
                # links van item0
                cur = cur.children[0]
            elif len(cur.items) == 1 or searchKey < self.getKey(cur.items[1]):
                # tussen item0 en item1 (of rechts van item0 bij 2-node)
                cur = cur.children[1]
            else:
                # rechts van item1
                cur = cur.children[2]

        return None, False

    #---------- INSERT ----------
    #DISCLAIMER: ChatGPT is gebruikt ter vervollediging van deze functie (vooral bij FASE 3 - het splitten)
    def insertItem(self, treeItem):
        """
        CONTRACT: insertItem(treeItem)
        Input:
          - treeItem: TreeItemType (met key/value)
        Werking (in grote fases):
          1) Afdalen tot een leaf waar het item hoort
          2) Item toevoegen in die leaf (gesorteerd houden)
          3) Als node overvol wordt (3 items): splitten en omhoog propagateren
        Output:
          - bool (True als toegevoegd, False als key al bestond)
        Precondities:
          - getKey(treeItem) is vergelijkbaar met andere keys
        Postcondities:
          - bij True: item zit in de boom, boom blijft geldig (gebalanceerd)
          - bij False: boom is onveranderd
        """

        #---------- FASE 0: DUPLICATE KEY SNEL BEREKENEN ----------
        # (handig om later ook te printen bij debugging)
        ins_key = self.getKey(treeItem)

        #---------- FASE 1: ALS BOOM LEEG IS -> ROOT MAKEN ----------
        if self.root is None:
            self.root = Node(items=[treeItem], children=[])
            return True

        #---------- FASE 1: AFDALEN ----------
        path = []  # bevat (ouderNode, genomenChildIndex)
        cur = self.root

        while True:
            #----- DUPLICATE CHECK IN HUIDIGE NODE -----
            for it in cur.items:
                if self.getKey(it) == ins_key:
                    return False

            #----- STOP ALS WE IN LEAF ZIJN -----
            if cur.isLeaf():
                break

            #----- KIES KIND INDEX OP BASIS VAN KEYS IN NODE -----
            k0 = self.getKey(cur.items[0])
            if ins_key < k0:
                idx = 0
            elif len(cur.items) == 1 or ins_key < self.getKey(cur.items[1]):
                idx = 1
            else:
                idx = 2

            #----- PAD BIJHOUDEN (voor splits later) -----
            path.append((cur, idx))
            cur = cur.children[idx]

        #---------- FASE 2: TOEVOEGEN IN LEAF ----------
        cur.items.append(treeItem)
        cur.items.sort(key=self.getKey)

        #---------- FASE 3: SPLITTEN ALS 3 ITEMS ----------
        # Een 2-3 node mag max 2 items hebben.
        # Als we er 3 hebben: [a,b,c]
        # - b (mid) gaat omhoog
        # - a wordt linkerkind
        # - c wordt rechterkind
        while len(cur.items) == 3:
            # (optioneel debug voor splits)
            # print("S", ins_key)

            left_item = cur.items[0]
            mid_item = cur.items[1]
            right_item = cur.items[2]

            #----- MAAK 2 NIEUWE NODES -----
            left_node = Node(items=[left_item], children=[])
            right_node = Node(items=[right_item], children=[])

            #----- ALS cur INTERN WAS: VERDEEL KINDEREN (4 -> 2 + 2) -----
            if not cur.isLeaf():
                left_node.children = cur.children[:2]
                right_node.children = cur.children[2:]

            #----- ALS cur ROOT WAS: NIEUWE ROOT MAKEN -----
            if not path:
                self.root = Node(items=[mid_item], children=[left_node, right_node])
                return True

            #----- ANDERS: MID ITEM NAAR PARENT PUSHEN -----
            parent, taken_idx = path.pop()

            # Vervang in parent 1 kind (cur) door 2 kinderen (left_node, right_node)
            parent.children.pop(taken_idx)
            parent.children.insert(taken_idx, left_node)
            parent.children.insert(taken_idx + 1, right_node)

            # Mid item bij parent.items steken en sorteren
            parent.items.append(mid_item)
            parent.items.sort(key=self.getKey)

            # Nu kan parent ook overflowen -> ga verder omhoog
            cur = parent

        return True

    #---------- IN ORDER ----------
    def inorderTraverse(self, visit):
        """
        CONTRACT: inorderTraverse(visit)
        Input:
          - visit: functie die je toepast op elk item (hier: op value)
        Werking:
          - Inorder traversal (gesorteerde volgorde op key)
        Output:
          - None
        Precondities:
          - visit is een callable
        Postcondities:
          - boom blijft onveranderd
        """
        def recursive(node):
            #----- BASIS: lege node -----
            if node is None:
                return

            #----- LEAF: gewoon items bezoeken in volgorde -----
            if node.isLeaf():
                visit(node.items[0]["value"])
                if len(node.items) == 2:
                    visit(node.items[1]["value"])
                return

            #----- INTERN: children + items in inorder -----
            recursive(node.children[0])
            visit(node.items[0]["value"])
            recursive(node.children[1])

            if len(node.items) == 2:
                visit(node.items[1]["value"])
                recursive(node.children[2])

        recursive(self.root)

    #---------- DELETE ----------
    #DISCLAIMER: ChatGPT is gebruikt ter vervollediging van deze functie (vooral bij het delete_rec gedeelte)
    def deleteItem(self, searchKey):
        """
        CONTRACT: deleteItem(searchKey)
        Input:
          - searchKey: key van het item dat je wil verwijderen
        Werking (kort):
          1) Zoek het item.
          2) Als in leaf: verwijder rechtstreeks.
          3) Als intern: vervang door successor (kleinste in rechter-subtree) en delete daar.
          4) Als een node 0 items krijgt (underflow):
             - herverdelen (borrow) als sibling 2 items heeft
             - anders samenvoegen (merge)
          5) Root-fix: root mag niet leeg blijven met meerdere lagen.
        Output:
          - bool: True als verwijderd, False als niet gevonden
        Precondities:
          - searchKey vergelijkbaar met keys in de boom
        Postcondities:
          - bij True: item is weg en boom blijft geldig
          - bij False: boom onveranderd
        """
        if self.root is None:
            return False

        deleted = False

        #---------- HELPER: MIN ITEM IN SUBTREE ----------
        def min_item(node):
            """
            Geeft het item met kleinste key in deze subtree.
            (successor zoeken doe je via rechterkind en dan steeds links)
            """
            cur = node
            while not cur.isLeaf():
                cur = cur.children[0]
            return cur.items[0]

        #---------- HELPER: FIX UNDERFLOW ----------
        def fix_underflow(parent, idx):
            """
            parent: interne node
            idx: index van child in parent.children die 0 items heeft
            Werking:
              - Probeer eerst borrow (herverdelen) van links of rechts
              - Als dat niet kan: merge (samenvoegen) met links of rechts
            """
            child = parent.children[idx]

            left = parent.children[idx - 1] if idx - 1 >= 0 else None
            right = parent.children[idx + 1] if idx + 1 < len(parent.children) else None

            #-----------------------------------------
            # BORROW VAN LINKS (HERVERDELEN)
            #-----------------------------------------
            if left is not None and len(left.items) == 2:
                sep_index = idx - 1
                down = parent.items[sep_index]   # separator uit parent gaat naar child

                up = left.items.pop()            # grootste uit left gaat naar parent
                parent.items[sep_index] = up
                child.items.insert(0, down)

                # als interne nodes: ook 1 subtree verplaatsen
                if not left.isLeaf():
                    moved = left.children.pop()
                    child.children.insert(0, moved)

                # debug print: herverdeling + verwijderde key
                return

            #-----------------------------------------
            # BORROW VAN RECHTS (HERVERDELEN)
            #-----------------------------------------
            if right is not None and len(right.items) == 2:
                sep_index = idx
                down = parent.items[sep_index]   # separator uit parent gaat naar child
                up = right.items.pop(0)          # kleinste uit right gaat naar parent

                parent.items[sep_index] = up
                child.items.append(down)

                if not right.isLeaf():
                    moved = right.children.pop(0)
                    child.children.append(moved)

                return

            #-----------------------------------------
            # MERGE LEFT (SAMENVOEGEN)
            #-----------------------------------------
            if left is not None:
                sep_index = idx - 1
                sep_item = parent.items.pop(sep_index)

                # left + sep_item + child(=leeg) -> left wordt groter
                left.items.append(sep_item)

                if not left.isLeaf():
                    left.children.extend(child.children)

                parent.children.pop(idx)

                return

            #-----------------------------------------
            # MERGE RIGHT (SAMENVOEGEN)
            #-----------------------------------------
            if right is not None:
                sep_index = idx
                sep_item = parent.items.pop(sep_index)

                # child(=leeg) + sep_item + right -> child wordt samengevoegd
                child.items.append(sep_item)
                child.items.extend(right.items)

                if not child.isLeaf():
                    child.children.extend(right.children)

                parent.children.pop(idx + 1)

                return

        #---------- RECURSIEVE DELETE ----------
        def delete_rec(node, key):
            nonlocal deleted
            if node is None:
                return

            #-----------------------------------------
            # 1) KEY ZIT IN DEZE NODE?
            #-----------------------------------------
            for i, it in enumerate(node.items):
                if self.getKey(it) == key:
                    deleted = True

                    #---------------------------------
                    # CASE A: NODE IS LEAF -> DIRECT POP
                    # (geen herverdeling/samenvoeging nodig
                    #  als node nog 1 item overhoudt)
                    #---------------------------------
                    if node.isLeaf():
                        node.items.pop(i)
                        return

                    #---------------------------------
                    # CASE B: NODE IS INTERN
                    # - vervang item door successor
                    # - delete successor in rechter subtree
                    #---------------------------------
                    succ = min_item(node.children[i + 1])
                    node.items[i] = succ

                    delete_rec(node.children[i + 1], self.getKey(succ))

                    # underflow check op kind i+1
                    if len(node.children[i + 1].items) == 0:
                        fix_underflow(node, i + 1)
                    return

            #-----------------------------------------
            # 2) KEY NIET IN NODE
            # - als leaf: stop (niet gevonden)
            # - anders: daal af naar juiste kind
            #-----------------------------------------
            if node.isLeaf():
                return

            k0 = self.getKey(node.items[0])
            if key < k0:
                idx = 0
            elif len(node.items) == 1 or key < self.getKey(node.items[1]):
                idx = 1
            else:
                idx = 2

            delete_rec(node.children[idx], key)

            # underflow check op child idx
            if len(node.children[idx].items) == 0:
                fix_underflow(node, idx)

        #---------- START DELETE ----------
        delete_rec(self.root, searchKey)

        #---------- ROOT FIX ----------
        # root mag niet leeg blijven met kinderen
        if self.root is not None and len(self.root.items) == 0:
            if self.root.isLeaf():
                self.root = None
            else:
                self.root = self.root.children[0]

        return deleted


class TwoThreeTreeTable:
    def __init__(self):
        self.tree = TwoThreeTree()

    def tableIsEmpty(self):
        return self.tree.isEmpty()

    def tableLength(self):
        counter = 0
        for i in self.tree.inorderTraverse():
            counter += 1
        return counter

    def tableInsert(self, item):
        return self.tree.insertItem(item)

    def tableDelete(self, key):
        return self.tree.deleteItem(key)

    def tableRetrieve(self, key):
        return self.tree.retrieveItem(key)

    def traverseTable(self, visit):
        self.tree.inorderTraverse(visit)