# ============================================================================
# ADT.PY — hier vind je: DÉ plek om te wisselen van datastructuur-implementatie.
#
# Centrale plaats waar gekozen wordt welke concrete datastructuur-implementatie
# (uit prototypes/<student>/...) de applicatie gebruikt.
#
# Moet je op het examen een datastructuur vervangen (bv. een AVL-boom
# gebruiken voor de chocoladeshots)? Dan moet je normaal maar op EEN plaats
# de import aanpassen:
#   - voor de meeste tabellen (gebruikers, werknemers, prestaties,
#     bestellingen): StandaardTabel hieronder.
#   - voor de stock-tabellen (chocoladeshots + toppings): zie
#     SHOT_TABEL_KLASSE / TOPPING_TABEL_KLASSE in quetzal/Stocks.py.
# De rest van de code werkt via de tabel/stack/queue-contracten
# (tableInsert, tableRetrieve, ..., push/pop, enqueue/dequeue, ...) en moet
# dus niet aangepast worden zolang de nieuwe implementatie hetzelfde
# contract volgt.
#
# WELKE STUDENT-MAP GEBRUIKT WORDT: momenteel overal "imran" (zie de 4
# imports hieronder). Wil je een andere implementatie proberen (bv. om een
# bug te vermijden of een andere geavanceerde boom te testen)? Verander het
# mapnummer in de import, niet de rest van deze file.
# ============================================================================

from prototypes.imran.bst import BSTTable                          # standaard zoekboom -> table-contract (tableInsert/tableRetrieve/...)
from prototypes.imran.two_three_four_tree import TwoThreeFourTreeTable  # geavanceerde boom, gebruikt voor de stock (zie StockTabel hieronder)
from prototypes.imran.my_stack import MyStack                      # stack-contract (push/pop/isEmpty/getTop)
from prototypes.imran.my_queue import MyQueue                      # queue-contract (enqueue/dequeue/isEmpty/getFront)

# Tabel-implementatie voor gebruikers/werknemers/prestaties/bestellingen.
# Gebruikt in app.py::App.__init__ voor gebruiker_tabel/werknemer_tabel/
# prestatie_tabel/bestelling_tabel.
StandaardTabel = BSTTable

# Tabel-implementatie voor de stock (chocoladeshots + toppings).
# Gebruikt in Stocks.py als default voor SHOT_TABEL_KLASSE/TOPPING_TABEL_KLASSE.
StockTabel = TwoThreeFourTreeTable

# Gebruikt in app.py::App.__init__ voor werknemer_stack.
Stack = MyStack
# Gebruikt in app.py::App.__init__ voor bestelling_queue.
Queue = MyQueue
