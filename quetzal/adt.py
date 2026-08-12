"""
============================================================================
ADT.PY —> plek om te wisselen van datastructuur-implementatie
Als structuur aanpassen (bv. een AVL-boom
gebruiken voor de chocoladeshots)? Import enkel aanpassen:
voor meeste tabellen (gebruikers, werknemers, prestaties,
bestellingen): StandaardTabel hieronder.
voor stock-tabellen (chocoladeshots + toppings): zie
SHOT_TABEL_KLASSE / TOPPING_TABEL_KLASSE in quetzal/Stocks.py.
rest van code werkt via tabel/stack/queue-contracten
(tableInsert, tableRetrieve, ..., push/pop, enqueue/dequeue, ...) en moet
dus niet aangepast worden zolang de nieuwe implementatie hetzelfde
contract volgt.
WELKE STUDENT-MAP GEBRUIKT WORDT: IMRAN --> "imran"
==========================================================================
"""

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
