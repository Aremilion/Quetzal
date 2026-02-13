def createTreeItem(key,val):
    """
    CONTRACT: createTreeItem

    Doel:
        Maakt een TreeItem aan dat gebruikt wordt in de 2-3-boom.

    in:
        key : searchkey (vergelijkbaar met andere keys)
        val : bijhorende waarde

    out:
        item : dictionary met velden "key" en "value"

    precondities:
        - key is vergelijkbaar met andere keys (>, <, == werken)

    postcondities:
        - return-waarde is een dict met exact {"key": key, "value": val}
    """
    # We geven een dictionary terug met sleutel en waarde
    return {"key": key, "value":val}

class Node:
    """
    CONTRACT: Node

    Doel:
        Interne knoopstructuur voor de 2-3-boom.

    data:
        items    : lijst met TreeItems (max 2 items in een geldige 2-3-boomknoop)
        children : lijst met child-knopen (0 als leaf, anders 2 of 3)

    invariant (bedoeling van de structuur):
        - len(items) is normaal 1 of 2 (tijdelijk 3 tijdens split in insert)
        - len(children) is 0, 2 of 3 (tijdelijk 4 tijdens split in insert)
    """
    def __init__(self):
        """
        CONTRACT: Node.__init__

        Doel:
            Initialiseert een lege knoop.

        in:
            geen

        out:
            geen

        postcondities:
            - self.items is []
            - self.children is []
        """
        # items bevat de TreeItems in deze knoop (max 2 in stabiele toestand)
        self.items = [] #max 2 items
        # children bevat de kinderen van deze knoop (0 bij leaf, anders 2 of 3)
        self.children = [] # 0,2,3 childeen

    def is_leaf(self):
        """
        CONTRACT: Node.is_leaf

        Doel:
            Bepaalt of een node een blad (leaf) is.

        in:
            geen

        out:
            is_leaf : bool

        postcondities:
            - return True <=> len(self.children) == 0
            - node wordt niet aangepast
        """
        # Leaf betekent: geen kinderen
        return len(self.children) == 0

class TwoThreeTree:
    """
    CONTRACT: TwoThreeTree

    Doel:
        Implementeert een 2-3-boom met operaties:
        - insertItem
        - retrieveItem
        - deleteItem (met inorder successor)
        - inorderTraverse
        - save / load

    data:
        root : Node of None

    algemene postconditie bij bewerkingen:
        - de 2-3-boom eigenschappen blijven behouden
          (na eventuele splits/redistribute/merge)
    """
    def __init__(self):
        """
        CONTRACT: TwoThreeTree.__init__

        Doel:
            Initialiseert een lege boom.

        postcondities:
            - self.root is None
        """
        # Root is None zolang de boom leeg is
        self.root = None

    def isEmpty(self):
        """
        CONTRACT: TwoThreeTree.isEmpty

        Doel:
            Controleert of de boom leeg is.

        out:
            is_empty : bool

        postcondities:
            - return True <=> self.root is None
            - boom wordt niet aangepast
        """
        # Leeg als root None is
        return self.root is None

    #zoeken
    def retrieveItem(self, searchkey):
        """
        CONTRACT: TwoThreeTree.retrieveItem

        Doel:
            Zoekt een item op basis van searchkey.

        in:
            searchkey : sleutel die gezocht wordt

        out:
            value : de value van het gevonden item (of None)
            found : True als gevonden, anders False

        precondities:
            - searchkey is vergelijkbaar met keys in de boom

        postcondities:
            - boom wordt niet aangepast
            - als found True: value hoort bij item met key==searchkey
            - als found False: value is None
        """
        # Start bij de root
        node = self.root

        # Zolang we een node hebben om in te zoeken
        while node is not None:
            # i bepaalt welk item/child relevant is
            i = 0

            # Zoek de eerste itempositie waar searchkey <= item.key
            while i < len(node.items) and searchkey > node.items[i]["key"]:
                i += 1

            # Als de sleutel exact matcht op positie i, gevonden
            if i < len(node.items) and searchkey == node.items[i]["key"]:
                # Geef de value terug + True
                return node.items[i]["value"], True

            # Als dit een blad is en niet gevonden => bestaat niet in boom
            if node.is_leaf():
                return None, False

            # Ga naar het juiste kind om verder te zoeken
            node = node.children[i]

        # Als root None was (lege boom) of iets vreemds: niet gevonden
        return None, False

    def insertItem(self, item):
        """
        CONTRACT: TwoThreeTree.insertItem

        Doel:
            Voegt een TreeItem toe aan de 2-3-boom.

        in:
            item : TreeItem (dict met "key" en "value")

        out:
            success : bool (True)

        precondities:
            - item heeft item["key"] en item["value"]
            - item["key"] is vergelijkbaar met bestaande keys

        postcondities:
            - item zit in de boom op de correcte plaats volgens key
            - de boom blijft een geldige 2-3-boom (na splits indien nodig)
        """
        # Als boom leeg is, maken we een root en plaatsen we het item
        if self.root is None:
            self.root = Node()
            self.root.items.append(item)
            return True

        # Recursief inserten; dit kan een split teruggeven
        result = self.insert_rec(self.root, item)

        # root split: als insert_rec een (middle,left,right) teruggeeft,
        # moet er een nieuwe root gemaakt worden
        if result is not None:
            middle, left, right = result
            new_root = Node()
            new_root.items = [middle]
            new_root.children = [left, right]
            self.root = new_root

        return True



    def split_leaf(self, node):
        """
        CONTRACT: TwoThreeTree.split_leaf

        Doel:
            Splits een leaf-node met exact 3 items in 2 leaf-nodes en een middle-item.

        in:
            node : Node (leaf)

        out:
            middle_item : TreeItem dat naar boven gepromoveerd moet worden
            left_node   : Node met het kleinste item
            right_node  : Node met het grootste item

        precondities:
            - node.is_leaf() is True
            - len(node.items) == 3

        postcondities:
            - left_node en right_node zijn leaf-nodes
            - hun items zijn correct verdeeld (0e en 2e)
            - middle_item is het middelste item (1e)
        """
        #node.items heeft exact 3 items
        left_item = node.items[0]
        middle_item = node.items[1]
        right_item = node.items[2]

        #nieuwe child nodes maken
        left_node = Node()
        left_node.items = [left_item]

        right_node = Node()
        right_node.items = [right_item]

        return middle_item, left_node, right_node

    def insert_rec(self, node, item):
        """
        CONTRACT: TwoThreeTree.insert_rec

        Doel:
            Hulpmethode voor insertItem: voert insert uit in subtree met root 'node'.
            Geeft een split terug als node overflow krijgt.

        in:
            node : Node (huidige subtree-root)
            item : TreeItem

        out:
            None
            of (middle_item, left_node, right_node) indien split nodig is

        precondities:
            - node is niet None
            - item bevat "key" en "value"
            - item["key"] vergelijkbaar met bestaande keys

        postcondities:
            - item is toegevoegd in de subtree
            - als split: return beschrijft correct de split-actie
        """
        """
        Doet insert in subtree met root 'node'.
        Return:
        - None → geen split
        - (middle_item, left_node, right_node) → split nodig
        """
        # Basisgeval: node is een leaf
        if node.is_leaf():
            # Voeg het item toe aan de leaf
            node.items.append(item)
            # Sorteer de items op key zodat ze in oplopende volgorde staan
            node.items.sort(key=lambda x: x["key"])

            # Als er max 2 items zijn, is er geen overflow en geen split nodig
            if len(node.items)<3:
                return None

            #split leaf
            left = Node()
            right = Node()

            # Linker node krijgt het kleinste item
            left.items = [node.items[0]]
            # Middle wordt gepromoveerd naar parent
            middle = node.items[1]
            # Rechter node krijgt het grootste item
            right.items = [node.items[2]]

            # Geef split-structuur terug naar de caller
            return middle, left, right

        # Anders: interne node => bepaal naar welk kind we moeten afdalen
        i = 0
        # Zolang item.key groter is dan node.items[i].key, schuiven we i op
        while i < len(node.items) and item["key"] > node.items[i]["key"]:
            i+= 1
        # Recursief inserten in het geselecteerde kind
        result = self.insert_rec(node.children[i], item)

        # Als het kind niet split, moeten wij niets doen
        if result is None:
            return None

        #child is gesplit
        middle, left_child, right_child = result

        #middle in deze node steken op positie i (tussen de juiste keys)
        node.items.insert(i, middle)

        #children aanpassen: het originele kind vervangen door left_child
        node.children[i] = left_child
        # en right_child invoegen direct na left_child
        node.children.insert(i+1, right_child)

        # Als deze node nog geen overflow heeft, klaar
        if len(node.items) < 3:
            return None

        # Anders: deze node moet ook splitten
        left = Node()
        right = Node()

        # Linker node krijgt het kleinste item
        left.items = [node.items[0]]
        # Rechter node krijgt het grootste item
        right.items = [node.items[2]]

        # Kinderen worden verdeeld:
        # - left krijgt de eerste 2 children
        left.children = node.children[:2]
        # - right krijgt de overige children
        right.children = node.children[2:]

        # Middle item wordt gepromoveerd
        middle = node.items[1]

        return middle, left, right

    def inorderTraverse(self, visit):
        """
        CONTRACT: TwoThreeTree.inorderTraverse

        Doel:
            Voert een inorder traversal uit en roept visit(value) op in gesorteerde volgorde.

        in:
            visit : functie (callable) die 1 parameter verwacht: een value

        out:
            geen (effect via visit)

        precondities:
            - visit is callable
            - visit kan omgaan met de opgeslagen values

        postcondities:
            - de boom wordt niet aangepast
            - visit wordt opgeroepen voor alle items, in oplopende key-volgorde
        """
        # Lokale recursieve hulpfunctie
        def rec(node):
            # Als er geen node is, stop
            if node is None:
                return

            # leaf
            if node.is_leaf():
                # In een leaf: items staan al gesorteerd
                for item in node.items:
                    # visit de value van elk item
                    visit(item["value"])
                return

            # interne node met 1 item
            if len(node.items) == 1:
                # links subtree
                rec(node.children[0])
                # dan het item
                visit(node.items[0]["value"])
                # rechts subtree
                rec(node.children[1])
                return

            # interne node met 2 items
            # linker subtree
            rec(node.children[0])
            # eerste item
            visit(node.items[0]["value"])
            # midden subtree
            rec(node.children[1])
            # tweede item
            visit(node.items[1]["value"])
            # rechter subtree
            rec(node.children[2])

        # Start traversal aan de root
        rec(self.root)

    def delete_rec(self, node, key):
        """
        CONTRACT: TwoThreeTree.delete_rec

        Doel:
            Recursieve hulpfunctie voor deleteItem: verwijdert key uit subtree.

        in:
            node : huidige knoop (Node)
            key  : searchkey om te verwijderen

        out:
            deleted : bool (True als effectief verwijderd)
            node    : (mogelijk aangepaste) node

        precondities:
            - node is niet None
            - key is vergelijkbaar met keys in de boom

        postcondities:
            - als deleted True: key is verwijderd uit deze subtree
            - onderflow wordt opgevangen via fix_underflow
        """
        # case 1 LEAF
        if node.is_leaf():
            # Doorloop items en zoek key
            for i in range(len(node.items)):
                if node.items[i]["key"] == key:
                    # Verwijder het item op positie i
                    node.items.pop(i)
                    return True, node
            # Als niets gevonden in leaf: niet verwijderd
            return False, node  # <-- NA de loop

        #case 2: interne node
        # Kijk of key in deze interne node zelf zit
        for i in range(len(node.items)):
            if node.items[i]["key"] == key:
                #vervang door inorder successor:
                # successor zit in de rechter subtree van dit item (child i+1)
                successor, new_child = self.delete_min(node.children[i+1])
                # Vervang item door successor
                node.items[i] = successor
                # Update het kind waaruit min verwijderd werd
                node.children[i+1] = new_child

                # Fix eventuele underflow in dat kind
                self.fix_underflow(node, i+1)

                return True, node

        #key zit niet in deze node => daal af naar correct kind
        i = 0
        while i < len(node.items) and key > node.items[i]["key"]:
            i += 1

        # Verwijder recursief in child i
        deleted, child = self.delete_rec(node.children[i], key)
        # Zet aangepaste child terug
        node.children[i] = child

        # Fix underflow in dit child na delete
        self.fix_underflow(node, i)

        return deleted, node

    def delete_min(self, node):
        """
        CONTRACT: TwoThreeTree.delete_min

        Doel:
            Verwijdert en retourneert het kleinste item (inorder successor-hulp),
            typisch gebruikt bij delete in interne knopen.

        in:
            node : subtree root

        out:
            item : het kleinste TreeItem uit deze subtree
            node : aangepaste subtree root

        precondities:
            - node is niet None

        postcondities:
            - het kleinste item is uit de subtree verwijderd
            - underflow in de linkerkant wordt hersteld via fix_underflow
        """
        if node.is_leaf():
            # In een leaf zit het kleinste item op index 0 (items gesorteerd)
            item = node.items.pop(0)
            return item, node

        # Anders: ga steeds naar het meest linkse kind
        item, child = self.delete_min(node.children[0])
        # Update dat kind
        node.children[0] = child

        # Herstel mogelijke underflow na verwijderen in child[0]
        self.fix_underflow(node, 0)

        return item, node

    def deleteItem(self, key):
        """
        CONTRACT: TwoThreeTree.deleteItem

        Doel:
            Verwijdert een item met gegeven key uit de boom.

        in:
            key : searchkey

        out:
            deleted : bool (True als verwijderd, anders False)

        precondities:
            - key is vergelijkbaar met keys in de boom

        postcondities:
            - als deleted True: item met key is weg
            - boom blijft geldig (redistribute/merge toegepast indien nodig)
            - root wordt aangepast als root leeg wordt
        """
        # Als boom leeg is, kan er niets verwijderd worden
        if self.root is None:
            return False

        # Recursieve delete vanaf root
        deleted, self.root = self.delete_rec(self.root, key)

        #root mag speciaal behandeld worden
        # Als root geen items meer heeft, "collapse" root
        if self.root is not None and len(self.root.items) == 0:
            if self.root.children:
                # Als er kinderen zijn, wordt eerste kind de nieuwe root
                self.root = self.root.children[0]
            else:
                # Anders wordt de boom leeg
                self.root = None
        return deleted

    def borrow_from_left(self, parent, index):
        """
        CONTRACT: TwoThreeTree.borrow_from_left

        Doel:
            Herverdeling (redistribute) waarbij een item van de linkersibling gebruikt wordt
            om een lege/te kleine child te herstellen.

        in:
            parent : Node (parent van child)
            index  : index van de child die underflow heeft

        out:
            geen

        precondities:
            - index > 0
            - parent.children[index-1] heeft 2 items (kan uitlenen)

        postcondities:
            - child krijgt 1 item erbij
            - parent-items worden correct aangepast
            - indien nodig schuift ook 1 child-pointer mee
        """
        left = parent.children[index - 1]
        child = parent.children[index]

        #item uit parent naar child (parent item schuift naar beneden)
        child.items.insert(0, parent.items[index-1])

        #item uit left naar parent (left leent grootste uit)
        parent.items[index - 1] = left.items.pop()

        #eventueel children verplaatsen (bij interne nodes)
        if left.children:
            child.children.insert(0, left.children.pop())

    def borrow_from_right(self, parent, index):
        """
        CONTRACT: TwoThreeTree.borrow_from_right

        Doel:
            Herverdeling (redistribute) waarbij een item van de rechtersibling gebruikt wordt
            om een lege/te kleine child te herstellen.

        in:
            parent : Node
            index  : index van child met underflow

        precondities:
            - index < len(parent.children)-1
            - parent.children[index+1] heeft 2 items (kan uitlenen)

        postcondities:
            - child krijgt 1 item erbij
            - parent-items worden correct aangepast
            - indien nodig schuift ook 1 child-pointer mee
        """
        right = parent.children[index+1]
        child = parent.children[index]

        #item uit parent naar child (parent item schuift naar beneden)
        child.items.append(parent.items[index])

        #item uit right naar parent (right leent kleinste uit)
        parent.items[index] = right.items.pop(0)

        #eventueel children verplaatsen
        if right.children:
            child.children.append(right.children.pop(0))

    def merge_with_left(self, parent, index):
        """
        CONTRACT: TwoThreeTree.merge_with_left

        Doel:
            Samenvoeging (merge) van child met zijn linkersibling via een parent-item.
            Dit wordt gebruikt als herverdelen niet mogelijk is.

        in:
            parent : Node
            index  : index van de child die gemerged wordt (met index-1)

        precondities:
            - index > 0
            - child heeft underflow (meestal 0 items)
            - siblings kunnen niet uitlenen

        postcondities:
            - linkersibling bevat nu: (parent-item) + (child.items) erbij
            - parent verliest 1 item en 1 child-pointer
        """
        left = parent.children[index-1]
        child = parent.children[index]

        #parent item naar left (parent item zakt naar beneden)
        left.items.append(parent.items.pop(index-1))

        #items van child naar left
        left.items.extend(child.items)

        #children meenemen (als interne nodes)
        if child.children:
            left.children.extend(child.children)

        #child verwijderen uit parent.children
        parent.children.pop(index)

    def fix_underflow(self, parent, index):
        """
        CONTRACT: TwoThreeTree.fix_underflow

        Doel:
            Herstelt underflow in parent.children[index] (child met 0 items)
            door eerst te proberen herverdelen, anders mergen.
            Volgt de cursusregel:
              - eerst redistribute proberen (ook als dat rechts is)
              - als beide kunnen lenen: kies links
              - als merge mogelijk met keuze: kies left merge

        in:
            parent : Node
            index  : int (child index)

        out:
            geen

        precondities:
            - parent is niet None
            - 0 <= index < len(parent.children)

        postcondities:
            - na afloop heeft het child op die positie geen underflow meer,
              of parent wordt kleiner door merge (en kan zelf later underflowen)
        """
        child = parent.children[index]

        # Als child nog items heeft, is er geen underflow
        if len(child.items) > 0:
            return

        # links: als linkersibling 2 items heeft, kan die lenen
        if index > 0 and len(parent.children[index - 1].items) == 2:
            self.borrow_from_left(parent, index)
            return

        # rechts: als rechtersibling 2 items heeft, kan die lenen
        if index < len(parent.children) - 1 and len(parent.children[index + 1].items) == 2:
            self.borrow_from_right(parent, index)
            return  # <-- DIT WAS DE BUG

        # merge (left voorkeur)
        if index > 0:
            self.merge_with_left(parent, index)
        else:
            self.merge_with_left(parent, index + 1)

    def save(self):
        """
        CONTRACT: TwoThreeTree.save

        Doel:
            Zet de boom om naar een dictionaryrepresentatie volgens cursusformaat.
            Er worden enkel keys opgeslagen in "root".

        out:
            data : dict of None (bij lege boom)

        postcondities:
            - boom wordt niet aangepast
            - output volgt het formaat:
                {"root":[...], "children":[...]}  (children optioneel)
        """
        def save_node(node):
            """
            CONTRACT: save_node (inner function)

            Doel:
                Recursief een Node omzetten naar dict.

            in:
                node : Node of None

            out:
                dict of None
            """
            if node is None:
                return None

            data = {
                "root": [item["key"] for item in node.items]
            }

            if node.children:
                data["children"] = [save_node(child) for child in node.children]

            return data

        return save_node(self.root)

    def load(self, data):
        """
        CONTRACT: TwoThreeTree.load

        Doel:
            Bouwt een boom op uit een dictionaryrepresentatie (zoals save()).

        in:
            data : dict of None

        out:
            geen

        precondities:
            - data is None of een dict met minstens key "root"
            - als "children" aanwezig: is dat een lijst van geldige subtrees

        postcondities:
            - self.root is de gereconstrueerde boom
            - de boomstructuur komt overeen met data
        """
        def load_node(d):
            """
            CONTRACT: load_node (inner function)

            Doel:
                Recursief een dict omzetten naar Node.

            in:
                d : dict of None

            out:
                node : Node of None

            postcondities:
                - node.items wordt opgebouwd uit createTreeItem(k,k) voor elke key k
            """
            if d is None:
                return None

            node = Node()

            # keys omzetten naar TreeItems
            node.items = [createTreeItem(k, k) for k in d["root"]]

            if "children" in d:
                node.children = [load_node(child) for child in d["children"]]

            return node

        self.root = load_node(data)