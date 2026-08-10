# Basisklasse voor alles wat in de stock zit (chocoladeshots én toppings).
#
# `soort` is de naam waarmee het invoerformaat, de log én Stocks.py naar dit
# ingrediënt verwijzen (bv. "honing", "wit"). Elk Item kent zijn eigen soort,
# zodat Stock.voeg_toe() het juiste item in de juiste tabel kan steken zonder
# per ingrediënt-klasse een aparte isinstance-check te moeten doen (vergelijk
# dit met hoe Werknemer/Gebruiker zichzelf identificeren via `self.key`).
class Item:
    def __init__(self, id, vervaldatum, prijs, soort):
        self.id = id
        self.vervaldatum = vervaldatum
        self.prijs = prijs
        self.soort = soort

    @property
    def key(self):
        return self.id
