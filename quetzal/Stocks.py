# ADT Stock
# Bevat voorraad van verschillende producten
# Gebruikt tabellen van objecten, geen tellers

from quetzal.adt import StockTabel
from quetzal.Chocoladeshot import Chocoladeshot
from quetzal.Honing import Honing
from quetzal.Marshmallow import Marshmallow
from quetzal.Chilipeper import Chilipeper


class Stock:
    # Welke tabel-klasse gebruikt wordt voor de chocoladeshots, los van die
    # voor de toppings. Vraagt de opdracht om enkel de chocoladeshots in een
    # andere boom (bv. AVL) op te slaan? Pas dan enkel SHOT_TABEL_KLASSE aan.
    SHOT_TABEL_KLASSE = StockTabel
    TOPPING_TABEL_KLASSE = StockTabel

    def __init__(self):
        """
        Initialiseer een nieuwe stock
        :postconditie: Alle voorraden zijn geïnitialiseerd als lege bomen
        """
        self.wit = self.SHOT_TABEL_KLASSE()
        self.melk = self.SHOT_TABEL_KLASSE()
        self.bruin = self.SHOT_TABEL_KLASSE()
        self.zwart = self.SHOT_TABEL_KLASSE()
        self.honing = self.TOPPING_TABEL_KLASSE()
        self.marshmallows = self.TOPPING_TABEL_KLASSE()
        self.chilipepers = self.TOPPING_TABEL_KLASSE()

    def voeg_toe(self, item):
        """
        Voeg een item toe aan de juiste stock
        """
        if item is None:
            raise ValueError("Item kan niet None zijn")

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
        """Haalt het item met het laagste ID (oudste) uit de stock voor dit type."""
        tree = self._get_tree_for_name(ingredient_naam)
        if tree and not tree.tableIsEmpty():
            # Het tabel-contract heeft geen 'getMin': we lopen in-order
            # (op ID, dus oplopend) en onthouden enkel het eerste resultaat.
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
        """Geeft de juiste stock-tabel terug op basis van de naam uit het script."""
        tabellen = {
            "wit": self.wit,
            "melk": self.melk,
            "bruin": self.bruin,
            "zwart": self.zwart,
            "honing": self.honing,
            "marshmallow": self.marshmallows,
            "chilipeper": self.chilipepers,
        }
        return tabellen.get(name)
