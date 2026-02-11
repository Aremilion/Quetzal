class Chilipeper:
    def __init__(self, id, vervaldatum):
        self.zoeksleutel = id
        self.prijs=0.25
        self.vervaldatum=vervaldatum

    def gebruik(self):
        """
        Gebruikt chilipeper als toevoeging.

        :return: True

        Precondities:
        - chilipeper is op voorraad

        Postcondities:
        - voorraad chilipeper is verminderd met 1
        """
        return True
