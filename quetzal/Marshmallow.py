# ============================================================================
# MARSHMALLOW.PY — hier vind je: het Item-type "marshmallow" (een topping).
# Zelfde patroon als Honing.py — zie dat bestand voor de uitgebreide uitleg
# per regel als je dit kopieert voor een nieuw topping-type.
# ============================================================================

# ADT Marshmallow
# Bevat informatie over een marshmallow toevoeging
# Zoeksleutel: id

from quetzal.Item import Item  # basisklasse: levert id/vervaldatum/prijs/soort + self.key

class Marshmallow(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe marshmallow portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe marshmallow portie is aangemaakt met prijs 0.75 EUR
        """
        # prijs = 0.75 EUR (vast); soort = "marshmallow" (moet matchen met
        # constants.py::TOPPING_TYPES en app.py::TOPPING_KLASSEN).
        super().__init__(id, vervaldatum, 0.75, "marshmallow")
