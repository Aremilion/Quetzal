# ============================================================================
# ITEM.PY — hier vind je: de basisklasse voor alles wat in de stock zit.
#
# Chocoladeshot, Honing, Marshmallow en Chilipeper (elk in hun eigen bestand)
# erven allemaal van Item. Zij vullen in hun __init__ enkel prijs + soort in
# en roepen verder gewoon super().__init__(...) aan — zie die bestanden voor
# het kopieer-patroon als je een nieuw ingrediënt-type toevoegt.
#
# NIEUW ATTRIBUUT NODIG OP ELK INGREDIËNT (bv. een kortingspercentage)? Voeg
# het hier toe in Item.__init__, dan erven alle subklassen het automatisch.
# ============================================================================

class Item:
    def __init__(self, id, vervaldatum, prijs, soort):
        """
        :param id: unieke identifier van dit ene exemplaar (bv. deze ene marshmallow) -> ook de zoeksleutel (self.key)
        :param vervaldatum: vervaldatum van dit exemplaar
        :param prijs: prijs in euro van dit ingrediënt (per stuk)
        :param soort: naam van het ingrediënt-type, bv. "honing" of "wit" —
            dit is de waarde uit constants.py / het invoerformaat, en Stocks.py
            gebruikt precies deze waarde om het item in de juiste tabel te
            steken (Stock.voeg_toe leest item.soort uit).
        """
        self.id = id  # uniek, oplopend nummer (zie App._shot_id / App._topping_id die dit ophogen)
        self.vervaldatum = vervaldatum  # bv. "2030-5-1", wordt momenteel enkel opgeslagen, niet gebruikt in logica
        self.prijs = prijs  # euro per stuk, wordt opgeteld in Chocolademelk.bereken_prijs()
        self.soort = soort  # bv. "honing", "wit", ... -> sleutel in Stock._tabellen (zie Stocks.py)

    @property
    def key(self):
        # Zoeksleutel voor de stock-tabellen (BST/2-3-4-boom): oplopend op id,
        # dus de OUDSTE toevoeging (laagste id) komt als eerste in de boom.
        # Stocks.neem_eerste() gebruikt dit om altijd het oudste item te pakken.
        return self.id
