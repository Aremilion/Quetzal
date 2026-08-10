# ============================================================================
# CHOCOLADESHOT.PY — hier vind je: het Item-type voor de 4 kleuren
# chocoladeshot (wit/melk/bruin/zwart). ÉÉN klasse voor alle 4 kleuren
# (in tegenstelling tot de toppings, die elk hun eigen bestand hebben) —
# de kleur wordt gewoon als parameter meegegeven.
#
# NIEUWE CHOCOLADEKLEUR TOEVOEGEN (bv. "goud")? Enkel constants.py::
# CHOCOLADE_TYPES aanpassen, deze klasse hoeft niet aangepast te worden.
# ============================================================================

# ADT Chocoladeshot
# Bevat informatie over een chocoladeshot toevoeging
# Zoeksleutel: id

from quetzal.Item import Item  # basisklasse: levert id/vervaldatum/prijs/soort + self.key

class Chocoladeshot(Item):
    def __init__(self, id, chocolade_type, vervaldatum, prijs):
        """
        Initialiseer een nieuw chocoladeshot

        :param id: Unieke identifier
        :param chocolade_type: Type chocolade (wit, melk, bruin, zwart)
        :param vervaldatum: Vervaldatum van het product
        :preconditie: chocolade_type is een van ['wit', 'melk', 'bruin', 'zwart']
        :postconditie: Een nieuw chocoladeshot is aangemaakt met prijs 1 EUR

        Uitbreidingspunt: voor "light" chocoladeshots (enkel toegelaten bij
        chocolade_type 'wit' of 'melk') zou je hier een extra parameter
        (bv. `light: bool`) en een validatie op chocolade_type toevoegen.
        """
        # chocolade_type IS de `soort` van dit Item (zie Item.py): er is geen
        # aparte Wit/Melk/Bruin/Zwart-klasse, één Chocoladeshot-klasse dekt
        # alle vier de kleuren via deze parameter. Hierdoor kan Stocks.py dit
        # object net als elk ander Item via item.soort in de juiste tabel
        # steken, zonder dat Stocks.py de kleur apart hoeft te kennen.
        super().__init__(id, vervaldatum, prijs, chocolade_type)
        # Los attribuut, zelfde waarde als self.soort: bewaard onder zijn
        # eigen (duidelijkere) naam omdat "chocolade_type" in dit domein een
        # herkenbaarder begrip is dan het generieke "soort" van Item.
        self.chocolade_type = chocolade_type
