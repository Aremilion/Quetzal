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

from prototypes.imran.bst import BSTTable
from prototypes.imran.two_three_four_tree import TwoThreeFourTreeTable
from prototypes.imran.my_stack import MyStack
from prototypes.imran.my_queue import MyQueue

# Tabel-implementatie voor gebruikers/werknemers/prestaties/bestellingen.
StandaardTabel = BSTTable

# Tabel-implementatie voor de stock (chocoladeshots + toppings).
StockTabel = TwoThreeFourTreeTable

Stack = MyStack
Queue = MyQueue
