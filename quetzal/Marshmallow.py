# ADT Marshmallow
# Bevat informatie over een marshmallow toevoeging
# Zoeksleutel: id

from quetzal.Item import Item

class Marshmallow(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe marshmallow portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe marshmallow portie is aangemaakt met prijs 0.75 EUR
        """
        super().__init__(id, vervaldatum, 0.75, "marshmallow")