# ============================================================================
# CHILIPEPER.PY — hier vind je: het Item-type "chilipeper" (een topping).
# Zelfde patroon als Honing.py — zie dat bestand voor de uitgebreide uitleg
# per regel als je dit kopieert voor een nieuw topping-type.
# ============================================================================

# ADT Chilipeper
# Bevat informatie over een chilipeper toevoeging
# Zoeksleutel: id

from quetzal.Item import Item  # basisklasse: levert id/vervaldatum/prijs/soort + self.key

class Chilipeper(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe chilipeper portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe chilipeper portie is aangemaakt met prijs 0.25 EUR
        """
        # prijs = 0.25 EUR (vast); soort = "chilipeper" (moet matchen met
        # constants.py::TOPPING_TYPES en app.py::TOPPING_KLASSEN).
        super().__init__(id, vervaldatum, 0.25, "chilipeper")
