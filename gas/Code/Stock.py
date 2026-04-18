from opdracht.Code.BST import BSTTable

class Stocks:
    def __init__(self):
        """
        Initialiseert 7 aparte tabellen, één per ingrediënt soort.
        Elke tabel bevat aparte objecten (geen tellers!).
        """
        self.wit = BSTTable()
        self.melk = BSTTable()
        self.bruin = BSTTable()
        self.zwart = BSTTable()
        self.honing = BSTTable()
        self.marshmallow = BSTTable()
        self.chilipeper = BSTTable()

    def _get_tabel(self, soort):
        """
        Hulpmethode: geeft de juiste tabel terug op basis van de soort string.

        :param soort: "wit", "melk", "bruin", "zwart", 
                      "honing", "marshmallow" of "chilipeper"
        :return: de bijhorende tabel
        """
        return getattr(self, soort)

    def voeg_item_toe(self, item, soort):
        """
        Voegt één ingrediënt-object toe aan de juiste tabel.

        :param item: een Shot of Topping object
        :param soort: string, de soort van het ingrediënt

        Precondities:
        - item is een Shot of Topping object
        - soort is een geldige soort string

        Postcondities:
        - het object zit in de juiste tabel
        """
        tabel = self._get_tabel(soort)
        tabel.tableInsert(item)

    def verwijder_item(self, soort):
        """
        Verwijdert één object uit de tabel van de gegeven soort.
        Geeft het verwijderde object terug.

        :param soort: string
        :return: het verwijderde object, of None als tabel leeg is

        Precondities:
        - soort is een geldige soort string

        Postcondities:
        - één object is verwijderd uit de tabel
        - geeft het verwijderde object terug
        """
        tabel = self._get_tabel(soort)
        if tabel.tableIsEmpty():
            return None
        # haal de eerste zoeksleutel op en verwijder dat object
        item, gevonden = tabel.tableGetFirst()  #unpack correct
        sleutel = item.key  # haal de sleutel op uit het object
        tabel.tableDelete(sleutel)
        return item

    def is_beschikbaar(self, soort):
        """
        Controleert of er minstens 1 object beschikbaar is van de gegeven soort.

        :param soort: string
        :return: True als er minstens 1 object in de tabel zit, anders False

        Precondities:
        - soort is een geldige soort string

        Postcondities:
        - geeft True terug als tabel niet leeg is
        - geeft False terug als tabel leeg is
        """
        tabel = self._get_tabel(soort)
        return not tabel.tableIsEmpty()

    def aantal(self, soort):
        """
        Geeft het aantal objecten terug van de gegeven soort.

        :param soort: string
        :return: int, aantal objecten in de tabel

        Precondities:
        - soort is een geldige soort string

        Postcondities:
        - geeft het aantal objecten terug
        """
        tabel = self._get_tabel(soort)
        return tabel.tableLength()