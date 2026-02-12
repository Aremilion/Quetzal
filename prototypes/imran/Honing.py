# ADT Honing
# Bevat informatie over een honing toevoeging
# Zoeksleutel: id

class Honing:
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe honing portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe honing portie is aangemaakt met prijs 0.50 EUR
        """
        self.id = id
        self.vervaldatum = vervaldatum

        self.prijs = 0.5