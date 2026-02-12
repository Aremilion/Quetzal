# ADT Chilipeper
# Bevat informatie over een chilipeper toevoeging
# Zoeksleutel: id

class Chilipeper:
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe chilipeper portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe chilipeper portie is aangemaakt met prijs 0.25 EUR
        """
        self.id = id
        self.vervaldatum = vervaldatum

        self.prijs = 0.25