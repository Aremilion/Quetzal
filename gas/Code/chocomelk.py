class Chocolademelk:
    def __init__(self, id):
        """initialiseren van de Chocolademelk
            Precondities: valide data"""
        self.id = id
        self.prijs=2.00
        self.key = id

    def voeg_ingredient_toe(self, ingredient):
        """
        Voegt een ingredient toe aan de chocolademelk.

        :param ingredient: Ingredient object (bv Honing, Marshmallow)
        :return: None

        Precondities:
        - ingredient is niet None

        Postcondities:
        - ingredient zit in de lijst ingredients
        """

