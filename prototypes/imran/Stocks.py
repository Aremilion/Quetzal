# ADT Stock
# Bevat voorraad van verschillende producten
# Gebruikt tabellen van objecten, geen tellers
from two_three_four_tree import TwoThreeFourTree, createTreeItem

class Stock:
    def __init__(self):
        """
        Initialiseer een nieuwe stock
        :postconditie: Alle voorraden zijn geïnitialiseerd als lege lijsten
        """
        self.chocoladeshot = TwoThreeFourTree()  # Tabel van Chocoladeshot objecten
        self.honing = TwoThreeFourTree() # Tabel van Honing objecten
        self.marshmallow = TwoThreeFourTree()  # Tabel van Marshmallow objecten
        self.chilipeper = TwoThreeFourTree()  # Tabel van Chilipeper objecten

    def voeg_toe(self, item):
        """
        Voeg een item toe aan de juiste stock

        :param item: ChocoladeShot, Honing, Marshmallow of Chilipeper object
        :preconditie: item is niet None
        :postconditie: item is toegevoegd aan de juiste voorraad tabel
        """
        if item is None:
            raise ValueError("Item kan niet None zijn")

        # Gebruik isinstance() voor type checking
        from Chocoladeshot import Chocoladeshot
        from Honing import Honing
        from Marshmallow import Marshmallow
        from Chilipeper import Chilipeper

        if isinstance(item, Chocoladeshot):
            self.chocolade_shots.insertItem(createTreeItem(item.id, item))
            print(f"Stock: voeg chocoladeshot toe met id {item.id}, type {item.chocolade_type}")
        elif isinstance(item, Honing):
            self.honing.insertItem(createTreeItem(item.id, item))
            print(f"Stock: voeg honing toe met id {item.id}")
        elif isinstance(item, Marshmallow):
            self.marshmallows.insertItem(createTreeItem(item.id, item))
            print(f"Stock: voeg marshmallow toe met id {item.id}")
        elif isinstance(item, Chilipeper):
            self.chilipepers.insertItem(createTreeItem(item.id, item))
            print(f"Stock: voeg chilipeper toe met id {item.id}")
        else:
            raise ValueError(f"Onbekend item type: {type(item)}")

    def verwijder(self, item_id, type):
        """
        Verwijder een item uit de stock

        :param item_id: ID van het te verwijderen item
        :param type: Type item ('chocoladeshot', 'honing', 'marshmallow', 'chilipeper')
        :return: Het verwijderde item of None als niet gevonden
        """
        tree = self._get_tree_for_type(type)
        if tree:
            result = tree.retrieveItem(item_id)
            if result[1]:
                tree.deleteItem(item_id)
                print(f"Stock: verwijder {type} met id {item_id}")
                return result[0]
        return None

    def _get_tree_for_type(self, type):
        """Helper om de juiste boom te krijgen voor een type"""
        if type == "chocoladeshot":
            return self.chocoladeshot
        elif type == "honing":
            return self.honing
        elif type == "marshmallow":
            return self.marshmallow
        elif type == "chilipeper":
            return self.chilipeper
        else:
            raise ValueError(f"Ongeldig type: {type}")