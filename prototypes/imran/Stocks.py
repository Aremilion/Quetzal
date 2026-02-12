# ADT Stock
# Bevat voorraad van verschillende producten
# Gebruikt tabellen van objecten, geen tellers

class Stock:
    def __init__(self):
        """
        Initialiseer een nieuwe stock
        :postconditie: Alle voorraden zijn geïnitialiseerd als lege lijsten
        """
        self.chocoladeshot = []  # Tabel van Chocoladeshot objecten
        self.honing = []  # Tabel van Honing objecten
        self.marshmallow = []  # Tabel van Marshmallow objecten
        self.chilipeper = []  # Tabel van Chilipeper objecten

    def voeg_toe(self, item):
        """
        Voeg een item toe aan de juiste stock

        :param item: Chocoladeshot, Honing, Marshmallow of Chilipeper object
        :preconditie: item is niet None
        :postconditie: item is toegevoegd aan de juiste voorraad tabel
        """
        print(f"Stock: voeg toe {item}")

    def verwijder(self, item_id, type):
        """
        Verwijder een item uit de stock

        :param item_id: ID van het te verwijderen item
        :param type: Type item ('chocoladeshot', 'honing', 'marshmallow', 'chilipeper')
        :return: Het verwijderde item of None
        :preconditie: item_id bestaat in de stock
        :postconditie: item is verwijderd uit de juiste voorraad tabel
        """
        print(f"Stock: verwijder {type} met id {item_id}")
        return None