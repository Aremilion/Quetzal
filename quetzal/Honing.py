# ADT Honing
# Bevat informatie over een honing toevoeging
# Zoeksleutel: id

from quetzal.Item import Item

class Honing(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe honing portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe honing portie is aangemaakt met prijs 0.50 EUR
        """
        super().__init__(id, vervaldatum, 0.5, "honing")