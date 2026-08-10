# ADT Chilipeper
# Bevat informatie over een chilipeper toevoeging
# Zoeksleutel: id

from quetzal.Item import Item

class Chilipeper(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe chilipeper portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe chilipeper portie is aangemaakt met prijs 0.25 EUR
        """
        super().__init__(id, vervaldatum, 0.25, "chilipeper")