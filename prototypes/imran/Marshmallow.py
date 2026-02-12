# ADT Marshmallow
# Bevat informatie over een marshmallow toevoeging
# Zoeksleutel: id

class Marshmallow:
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe marshmallow portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe marshmallow portie is aangemaakt met prijs 0.75 EUR
        """
        self.id = id
        self.vervaldatum = vervaldatum

        self.prijs = 0.75