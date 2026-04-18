class Honing:
    def __init__(self, id,vervaldatum):
        """initialiseren van de Honing
            Precondities: valide data"""
        self.key = id
        self.prijs=0.5
        self.vervaldatum=vervaldatum




    def gebruik(self):
        """
        Gebruikt honing als topping.

        :return: True

        Precondities:
        - honing is op voorraad

        Postcondities:
        - voorraad honing is verminderd met 1
        """
        return True
