# ============================================================================
# STOCKS.PY — hier vind je: de klasse Stock, die alle voorraad beheert
# (chocoladeshots én toppings, één tabel per ingrediëntnaam).
#
# Snelgids per methode (zoek de header hieronder):
#   __init__       -> maakt de lege tabellen aan (op basis van constants.py)
#   voeg_toe        -> item bijvoegen aan voorraad (bv. bij "shot"/"honing"/
#                      "T stock ..." instructies in app.py)
#   heeft_voorraad  -> check vóór een bestelling of een ingrediënt op voorraad is
#   neem_eerste     -> haalt (en verwijdert) het oudste item van een soort
#                      (gebruikt bij het effectief samenstellen van een bestelling)
#   get_tabel       -> rauwe toegang tot één tabel (log-kolommen, tests)
#
# NIEUW INGREDIËNT TOEVOEGEN? Hier hoeft NIETS aangepast te worden — zie
# constants.py en readme.md.
# ============================================================================

# ADT Stock
# Bevat voorraad van verschillende producten
# Gebruikt tabellen van objecten, geen tellers

from quetzal.adt import StockTabel  # welke boom-implementatie gebruikt wordt (zie adt.py)
from quetzal.constants import CHOCOLADE_TYPES, TOPPING_TYPES  # single source of truth voor ingrediëntnamen


class Stock:
    # ------------------------------------------------------------------
    # Klasse-attributen: welke boom-implementatie per categorie.
    # Vraagt de opdracht om enkel de chocoladeshots in een andere boom
    # (bv. AVL) op te slaan? Pas dan ENKEL SHOT_TABEL_KLASSE aan, de rest
    # van deze klasse (en van app.py) blijft ongewijzigd werken zolang de
    # nieuwe implementatie hetzelfde tabel-contract volgt.
    # ------------------------------------------------------------------
    SHOT_TABEL_KLASSE = StockTabel     # boom-klasse voor wit/melk/bruin/zwart
    TOPPING_TABEL_KLASSE = StockTabel  # boom-klasse voor honing/marshmallow/chilipeper

    # ------------------------------------------------------------------
    # __init__ — bouwt de lege tabellen op, één per naam uit constants.py.
    # ------------------------------------------------------------------
    def __init__(self):
        """
        Initialiseer een nieuwe stock: één lege tabel per ingrediëntnaam uit
        constants.py (CHOCOLADE_TYPES gebruikt SHOT_TABEL_KLASSE, TOPPING_TYPES
        gebruikt TOPPING_TABEL_KLASSE).

        :postconditie: Alle voorraden zijn geïnitialiseerd als lege bomen

        Nieuw ingrediënt toevoegen? Hier hoeft NIETS aangepast te worden: zet
        de naam gewoon in constants.py (zie readme.md) en er verschijnt hier
        automatisch een tabel voor.
        """
        self._tabellen = {}  # dict: ingrediëntnaam (str) -> lege tabel-instantie
        for naam in CHOCOLADE_TYPES:               # "wit", "melk", "bruin", "zwart"
            self._tabellen[naam] = self.SHOT_TABEL_KLASSE()      # elk zijn eigen lege boom
        for naam in TOPPING_TYPES:                  # "honing", "marshmallow", "chilipeper"
            self._tabellen[naam] = self.TOPPING_TABEL_KLASSE()   # elk zijn eigen lege boom

    # ------------------------------------------------------------------
    # voeg_toe — item bijvoegen aan de juiste tabel op basis van item.soort.
    # Aanroepplekken: App._maak_chocoladeshots / App._maak_topping in app.py.
    # ------------------------------------------------------------------
    def voeg_toe(self, item):
        """
        Voeg één item toe aan de tabel die bij `item.soort` hoort.

        :param item: een Item-object (Chocoladeshot, Honing, Marshmallow, Chilipeper, ...)

        Precondities:
        - item is niet None en item.soort is een geldige ingrediëntnaam (zie constants.py)

        Postcondities:
        - het object zit in de juiste tabel

        Werkt voor élk Item-subtype zonder isinstance-checks: elk Item kent
        zijn eigen `soort` (zie Item.py), dus een nieuw ingrediënt-type moet
        hier niet apart vermeld worden.
        """
        if item is None:
            raise ValueError("Item kan niet None zijn")            # defensieve check, precondities garanderen dit normaal al
        if item.soort not in self._tabellen:
            raise ValueError(f"Onbekend ingrediënt: {item.soort}")  # soort ontbreekt in constants.py -> programmeerfout, geen stille fallback
        self._tabellen[item.soort].tableInsert(item)                # item in de juiste boom steken, key = item.id (zie Item.key)

    # ------------------------------------------------------------------
    # heeft_voorraad — "is er nog minstens 1 stuk van dit ingrediënt?"
    # Aanroepplek: App._verwerk_bestel_instructie in app.py (vóór een
    # bestelling gemaakt wordt, exact zoals de opdracht "tekort aan
    # ingrediënten" beschrijft).
    # ------------------------------------------------------------------
    def heeft_voorraad(self, ingredient_naam):
        """
        Controleert of er minstens 1 object beschikbaar is van de gegeven soort.

        :param ingredient_naam: string, bv. "wit" of "honing"
        :return: True als er minstens 1 object in de tabel zit, anders False
        """
        return not self._tabellen[ingredient_naam].tableIsEmpty()  # leeg opzoeken is O(1)/O(log n) afhankelijk van tabel-implementatie

    # ------------------------------------------------------------------
    # neem_eerste — haalt het OUDSTE item (laagste id) van een soort uit de
    # stock en geeft het terug. Aanroepplek: App._verwerk_bestel_instructie,
    # één keer per ingrediënt in de bestelling.
    # ------------------------------------------------------------------
    def neem_eerste(self, ingredient_naam):
        """
        Haalt het item met het laagste ID (oudste) uit de stock voor dit type.

        :param ingredient_naam: string
        :return: het verwijderde object, of None als de tabel leeg is
        """
        tabel = self._tabellen[ingredient_naam]
        if tabel.tableIsEmpty():
            return None  # geen voorraad -> niets om terug te geven (caller checkt normaal al heeft_voorraad() eerst)

        # Het tabel-contract heeft geen 'getMin': we lopen in-order
        # (op ID, dus oplopend) en onthouden enkel het eerste resultaat.
        target_item = [None]  # lijst i.p.v. losse variabele: zo kan de binnenste functie hem wél aanpassen (closure-truc)

        def vind_eerste(item):
            if target_item[0] is None:   # enkel het allereerste bezoek onthouden, de rest van de traversal negeren
                target_item[0] = item

        tabel.traverseTable(vind_eerste)  # in-order traversal -> bezoekt items van laagste naar hoogste id

        if target_item[0]:
            tabel.tableDelete(target_item[0].id)  # effectief uit de boom verwijderen, key = id
            return target_item[0]
        return None

    # ------------------------------------------------------------------
    # get_tabel — rauwe toegang tot de tabel van één ingrediënt.
    # Aanroepplekken: App._generate_log_row / App._bouw_html (stock-kolommen
    # van de log) en App.get_honing_stock_tabel (nodig voor tests/test_project.py).
    # ------------------------------------------------------------------
    def get_tabel(self, ingredient_naam):
        """
        Geeft de tabel terug die hoort bij een ingrediëntnaam.

        :param ingredient_naam: string, bv. "wit" of "honing"
        :return: de tabel voor dat ingrediënt

        Gebruikt door app.py om de stock-kolommen van de log te vullen, en
        door get_honing_stock_tabel() (nodig voor de tests).
        """
        return self._tabellen[ingredient_naam]
