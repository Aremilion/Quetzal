# ADT Marshmallow
# Bevat informatie over een marshmallow toevoeging
# Zoeksleutel: id

from Topping import Topping

class Marshmallow(Topping):
    def __init__(self, id, vervaldatum, prijs):
        """
        Initialiseer een nieuwe marshmallow portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe marshmallow portie is aangemaakt met prijs 0.75 EUR
        """
        super().__init__(id, vervaldatum, 0.75)