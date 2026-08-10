# ============================================================================
# HONING.PY — hier vind je: het Item-type "honing" (een topping).
#
# Dit is het KOPIEER-PATROON voor een nieuw topping-type: maak een nieuw
# bestand, erf van Item, en vul in __init__ enkel de vaste prijs + je eigen
# soort-naam in via super().__init__(id, vervaldatum, prijs, "jouw_naam").
# Zie ook Marshmallow.py / Chilipeper.py voor exact hetzelfde patroon, en
# readme.md sectie "Nieuw item toevoegen aan de winkel" voor de volledige
# checklist (constants.py + app.py::TOPPING_KLASSEN moeten ook aangepast).
# ============================================================================

# ADT Honing
# Bevat informatie over een honing toevoeging
# Zoeksleutel: id

from quetzal.Item import Item  # basisklasse: levert id/vervaldatum/prijs/soort + self.key

class Honing(Item):
    def __init__(self, id, vervaldatum):
        """
        Initialiseer een nieuwe honing portie

        :param id: Unieke identifier
        :param vervaldatum: Vervaldatum van het product
        :postconditie: Een nieuwe honing portie is aangemaakt met prijs 0.50 EUR
        """
        # prijs = 0.5 EUR (vast, zie opdracht); soort = "honing" (moet exact
        # overeenkomen met de naam in constants.py::TOPPING_TYPES en met de
        # key in app.py::TOPPING_KLASSEN, anders vindt Stock.voeg_toe() de
        # juiste tabel niet).
        super().__init__(id, vervaldatum, 0.5, "honing")
