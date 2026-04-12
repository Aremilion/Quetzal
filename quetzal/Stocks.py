# ADT Stock
# Bevat voorraad van verschillende producten
# Gebruikt tabellen van objecten, geen tellers
from prototypes.imran.two_three_four_tree import TwoThreeFourTreeTable

class Stock:
    def __init__(self):
        """
        Initialiseer een nieuwe stock
        :postconditie: Alle voorraden zijn geïnitialiseerd als lege bomen
        """
        self.wit = TwoThreeFourTreeTable()
        self.melk = TwoThreeFourTreeTable()
        self.bruin = TwoThreeFourTreeTable()
        self.zwart = TwoThreeFourTreeTable()
        self.honing = TwoThreeFourTreeTable()
        self.marshmallows = TwoThreeFourTreeTable()
        self.chilipepers = TwoThreeFourTreeTable()

    def voeg_toe(self, item):
        """
        Voeg een item toe aan de juiste stock
        """
        if item is None:
            raise ValueError("Item kan niet None zijn")

        from quetzal.Chocoladeshot import Chocoladeshot
        from quetzal.Honing import Honing
        from quetzal.Marshmallow import Marshmallow
        from quetzal.Chilipeper import Chilipeper

        if isinstance(item, Chocoladeshot):
            tree = self._get_tree_for_name(item.chocolade_type)
            if tree:
                tree.tableInsert(item)
        elif isinstance(item, Honing):
            self.honing.tableInsert(item)
        elif isinstance(item, Marshmallow):
            self.marshmallows.tableInsert(item)
        elif isinstance(item, Chilipeper):
            self.chilipepers.tableInsert(item)
        else:
            raise ValueError(f"Onbekend item type: {type(item)}")

    def heeft_voorraad(self, ingredient_naam):
        """Checkt of er minstens één item van dit type in stock is."""
        tree = self._get_tree_for_name(ingredient_naam)
        return tree and not tree.tableIsEmpty()

    def neem_eerste(self, ingredient_naam):
        """Haalt het item met het laagste ID uit de stock voor dit type."""
        tree = self._get_tree_for_name(ingredient_naam)
        if tree and not tree.tableIsEmpty():
            # In a BST or 2-3-4 tree, the "first" item in inorder traversal is the one with smallest key
            # Since our key is the ID, and we want the oldest (lowest ID), we can just pick the first one from traverse.
            # But the Table contract doesn't have a 'getMin' method.
            # However, we can use traverseTable and stop after the first item.
            target_item = [None]
            def vind_eerste(item):
                if target_item[0] is None:
                    target_item[0] = item

            tree.traverseTable(vind_eerste)

            if target_item[0]:
                tree.tableDelete(target_item[0].id)
                return target_item[0]
        return None

    def _get_tree_for_name(self, name):
        """Helper om de juiste boom te krijgen op basis van de naam in het script."""
        if name == "wit": return self.wit
        elif name == "melk": return self.melk
        elif name == "bruin": return self.bruin
        elif name == "zwart": return self.zwart
        elif name == "honing": return self.honing
        elif name == "marshmallow": return self.marshmallows
        elif name == "chilipeper": return self.chilipepers
        return None