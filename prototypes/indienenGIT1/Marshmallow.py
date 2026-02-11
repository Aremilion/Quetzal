class Marshmallow:
    def __init__(self, id , vervaldatum):
        self.zoeksleutel = id
        self.prijs=0.75
        self.vervaldatum=vervaldatum

    def gebruik(self):
        """
        Gebruikt marshmallow als topping.

        :return: True

        Precondities:
        - marshmallow is op voorraad

        Postcondities:
        - voorraad marshmallow is verminderd met 1
        """
        return True
