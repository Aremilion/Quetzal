from bst import createTreeItem


class Stocks:
    def __init__(self):
        """
        Initialiseert een lege BST voor stockbeheer.

        Postconditie:
        - self.stock is een lege MyBST
        """
        self.honingstock = createTreeItem()
        self.chocoshotstock = createTreeItem()
        self.chilipeperstock = createTreeItem()
        self.marshmallowstock = createTreeItem()
        self.chocomelkstock = createTreeItem()
    def voeg_item_toe(self, soort, aantal):
        """
        Voegt een nieuw soort item toe aan de stock (of verhoogt bestaand aantal).

        :param soort: string (bv "Honing", "Marshmallow", ...)
        :param aantal: int, hoeveelheid die toegevoegd wordt
        :return: None

        Precondities:
        - soort is niet None
        - aantal > 0

        Postcondities:
        - In de BST bestaat een node met key = soort
        - De waarde (aantal) is verhoogd met 'aantal'
        """

    def verlaag_item(self, soort, aantal=1):
        """
        Verlaagt de stock van een bepaald soort.

        :param soort: string
        :param aantal: int (standaard 1)
        :return: True als verlaging gelukt is, anders False

        Precondities:
        - soort bestaat in de BST
        - aantal > 0
        - huidige stock >= aantal

        Postcondities:
        - waarde in BST is verminderd met aantal
        """


    def is_beschikbaar(self, soort, aantal=1):
        """
        Controleert of een item beschikbaar is in voldoende hoeveelheid.

        :param soort: string
        :param aantal: int
        :return: True of False

        Precondities:
        - soort is niet None
        - aantal > 0

        Postcondities:
        - Geeft True terug als stock >= aantal
        - Geeft False terug anders
        """

