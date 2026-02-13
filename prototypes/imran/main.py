"""
Scenario 1 - Eenvoudig prototype
Enkel werknemers en bestellingen (geen stock, geen ingrediënten)
Implementatie met print statements zoals gevraagd
"""

from Bestelling import Bestelling
from Werknemer import Werknemer
from prototypes.imran.DoublyLinkedChain import LinkedChain
from prototypes.imran.my_stack import MyStack
from prototypes.imran.my_queue import MyQueue
from prototypes.imran.bst import BST, createTreeItem

# 1. Maak een werknemer A met een workload van 10 credits en plaats die in de ketting.
werknemerA = Werknemer("A", "Werknemer", "A", 10)
ketting = LinkedChain()
ketting.insert(1, werknemerA)
print("1. Maak een werknemer A met een workload van 10 credits en plaats die in de ketting.")

# 2. Voeg die toe aan de stack.
stack = MyStack()
stack.push(werknemerA)
print("2. Voeg die toe aan de stack.")

# 3. Maak een werknemer B met een workload van 3 credits en plaats die in de ketting.
werknemerB = Werknemer("B", "Werknemer", "B", 3)
ketting.insert(2, werknemerB)
print("3. Maak een werknemer B met een workload van 3 credits en plaats die in de ketting.")

# 4. Voeg die toe aan de stack.
stack.push(werknemerB)
print("4. Voeg die toe aan de stack.")

# 5. Maak een bestelling van 5 credits op tijdstip 0.
bestelling1 = Bestelling(1, 101, "tijdstip 0", 1001)
workload1 = 5
print("5. Maak een bestelling van 5 credits op tijdstip 0.")

# 6. Voeg die toe aan de queue.
queue = MyQueue()
queue.enqueue((bestelling1, workload1))
print("6. Voeg die toe aan de queue.")

# 7. Maak een bestelling van 8 credits op tijdstip 1.
bestelling2 = Bestelling(2, 102, "tijdstip 1", 1002)
workload2 = 8
print("7. Maak een bestelling van 8 credits op tijdstip 1.")

# 8. Voeg die toe aan de queue.
queue.enqueue((bestelling2, workload2))
print("8. Voeg die toe aan de queue.")

# 9. Zet de tijd op 2.
tijd = 2
print("9. Zet de tijd op 2.")

# 10. Lees de eerste bestelling uit de queue.
bestelling1_data = queue.dequeue()[0]
if bestelling1_data:
    bestelling1, workload1 = bestelling1_data
print("10. Lees de eerste bestelling uit de queue.")

# 11. Lees de eerste werknemer uit de stack.
werknemer = stack.pop()[0]
print("11. Lees de eerste werknemer uit de stack.")

# 12. Geef de bestelling aan de werknemer.
werknemer.ontvang_bestelling(bestelling1, workload1)
print("12. Geef de bestelling aan de werknemer.")

# 13. Lees de tweede bestelling uit de queue.
bestelling2_data = queue.dequeue()[0]
if bestelling2_data:
    bestelling2, workload2 = bestelling2_data
print("13. Lees de tweede bestelling uit de queue.")

# 14. Lees de tweede werknemer uit de stack.
werknemer2 = stack.pop()[0]
print("14. Lees de tweede werknemer uit de stack.")

# 15. Geef de bestelling aan de werknemer.
werknemer2.ontvang_bestelling(bestelling2, workload2)
print("15. Geef de bestelling aan de werknemer. Die heeft nu een hoeveelheid werk te doen bepaald door de bestelling.")

# 16. Verhoog de tijd.
tijd += 1
print("16. Verhoog de tijd.")

# 17. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.
bst = BST()
for w in [werknemer, werknemer2]:
    if w and w.bezig:
        w.werk()
print("17. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.")

# 18. Beslis of de werknemer klaar is of niet.
print("18. Beslis of de werknemer klaar is of niet. Zo ja, dan komt die terug op de stack en plaats je die bestelling in de binaire zoekboom.")
for w in [werknemer, werknemer2]:
    if w and not w.bezig and w.huidige_bestelling is None:
        stack.push(w)
        tree_item = createTreeItem(bestelling1.id if w == werknemer else bestelling2.id,
                                  bestelling1 if w == werknemer else bestelling2)
        bst.searchTreeInsert(tree_item)

# 19. Verhoog de tijd.
tijd += 1
print("19. Verhoog de tijd.")

# 20. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.
for w in [werknemer, werknemer2]:
    if w and w.bezig:
        w.werk()
print("20. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.")

# 21. Beslis of de werknemer klaar is of niet.
print("21. Beslis of de werknemer klaar is of niet. Zo ja, dan komt die terug op de stack en plaats je die bestelling in de binaire zoekboom.")
for w in [werknemer, werknemer2]:
    if w and not w.bezig and w.huidige_bestelling is None:
        stack.push(w)
        tree_item = createTreeItem(bestelling1.id if w == werknemer else bestelling2.id,
                                  bestelling1 if w == werknemer else bestelling2)
        bst.searchTreeInsert(tree_item)


"""
Scenario 2 - Complex prototype
Met gebruikers, chocolademelk, toevoegingen en stock
Implementatie met print statements zoals gevraagd
"""

from Werknemer import Werknemer
from Gebruiker import Gebruiker
from Chocolademelk import Chocolademelk
from Chocoladeshot import Chocoladeshot
from Honing import Honing
from Stocks import Stock
from prototypes.imran.DoublyLinkedChain import LinkedChain
from prototypes.imran.my_stack import MyStack
from prototypes.imran.my_queue import MyQueue
from prototypes.imran.bst import BST, createTreeItem

# Initialize system
ketting_gebruikers = LinkedChain()
ketting_werknemers = LinkedChain()
stack_werknemers = MyStack()
queue_bestellingen = MyQueue()
bst_bestellingen = BST()
stock = Stock()

# 1. Maak een gebruiker Els en plaats die in de ketting van alle gebruikers.
els = Gebruiker(1, "Els", "Janssens", "els@example.com")
print("1. Maak een gebruiker Els en plaats die in de ketting van alle gebruikers.")

# 2. Maak een gebruiker Tom en plaats die in de ketting van alle gebruikers.
tom = Gebruiker(2, "Tom", "Peeters", "tom@example.com")
ketting_gebruikers.insert(2, tom)
print("2. Maak een gebruiker Tom en plaats die in de ketting van alle gebruikers.")

# 3. Maak een werknemer A met een workload van 10 credits en plaats die in de ketting.
werknemerA = Werknemer("A", "Anna", "De Smet", 10)
ketting_werknemers.insert(1, werknemerA)
print("3. Maak een werknemer A met een workload van 10 credits en plaats die in de ketting.")

# 4. Voeg die toe aan de stack.
stack_werknemers.push(werknemerA)
print("4. Voeg die toe aan de stack.")

# 5. Maak een werknemer B met een workload van 3 credits en plaats die in de ketting.
werknemerB = Werknemer("B", "Bart", "Claes", 3)
ketting_werknemers.insert(2, werknemerB)
print("5. Maak een werknemer B met een workload van 3 credits en plaats die in de ketting.")

# 6. Voeg die toe aan de stack.
stack_werknemers.push(werknemerB)
print("6. Voeg die toe aan de stack.")

# 7. Els bestelt een chocolademelk zonder toevoegingen op tijdstip 0.
choco1 = Chocolademelk(101)
bestelling1 = els.bestel(choco1, 0)
workload1 = choco1.bereken_workload()
print("7. Els bestelt een chocolademelk zonder toevoegingen op tijdstip 0.")

# 8. Voeg die toe aan de queue.
queue_bestellingen.enqueue((bestelling1, choco1, workload1))
print("8. Voeg die toe aan de queue.")

# 9. Tom bestelt een chocolademelk met 2 chocoladeshots en 1 portie honing op tijdstip 1.
choco2 = Chocolademelk(102)
shot1 = Chocoladeshot(201, "melk", "2026-12-31")
shot2 = Chocoladeshot(202, "bruin", "2026-12-31")
honing = Honing(301, "2026-12-31")
choco2.voeg_toe(shot1)
choco2.voeg_toe(shot2)
choco2.voeg_toe(honing)
stock.voeg_toe(shot1)
stock.voeg_toe(shot2)
stock.voeg_toe(honing)
bestelling2 = tom.bestel(choco2, 1)
workload2 = choco2.bereken_workload()
print("9. Tom bestelt een chocolademelk met 2 chocoladeshots en 1 portie honing op tijdstip 1.")

# 10. Voeg die toe aan de queue.
queue_bestellingen.enqueue((bestelling2, choco2, workload2))
print("10. Voeg die toe aan de queue.")

# 11. Zet de tijd op 2.
tijd = 2
print("11. Zet de tijd op 2.")

# 12. Lees de eerste bestelling uit de queue.
bestelling1_data = queue_bestellingen.dequeue()[0]
if bestelling1_data:
    bestelling1, choco1, workload1 = bestelling1_data
print("12. Lees de eerste bestelling uit de queue.")

# 13. Lees de eerste werknemer uit de stack.
werknemer = stack_werknemers.pop()[0]
print("13. Lees de eerste werknemer uit de stack.")

# 14. Geef de bestelling aan de werknemer.
werknemer.ontvang_bestelling(bestelling1, workload1)
print("14. Geef de bestelling aan de werknemer.")

# 15. Lees de tweede bestelling uit de queue.
bestelling2_data = queue_bestellingen.dequeue()[0]
if bestelling2_data:
    bestelling2, choco2, workload2 = bestelling2_data
print("15. Lees de tweede bestelling uit de queue.")

# 16. Lees de tweede werknemer uit de stack.
werknemer2 = stack_werknemers.pop()[0]
print("16. Lees de tweede werknemer uit de stack.")

# 17. Geef de bestelling aan de werknemer.
werknemer2.ontvang_bestelling(bestelling2, workload2)
print("17. Geef de bestelling aan de werknemer. Die heeft nu een hoeveelheid werk te doen bepaald door de bestelling.")

# 18. Verhoog de tijd.
tijd += 1
print("18. Verhoog de tijd.")

# 19. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.
print("19. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload. Indien nodig pas je de stock aan.")
for w in [werknemer, werknemer2]:
    if w and w.bezig:
        w.werk()
        if w.resterend_werk == 0 and w.huidige_bestelling is None:
            if w == werknemer2 and bestelling2:
                stock.verwijder(201, "chocoladeshot")
                stock.verwijder(202, "chocoladeshot")
                stock.verwijder(301, "honing")

# 20. Beslis of de werknemer klaar is of niet.
print("20. Beslis of de werknemer klaar is of niet. Zo ja, dan komt die terug op de stack en plaats je die bestelling in de binaire zoekboom.")
for w in [werknemer, werknemer2]:
    if w and not w.bezig and w.huidige_bestelling is None:
        stack_werknemers.push(w)
        bestelling = bestelling1 if w == werknemer else bestelling2
        tree_item = createTreeItem(bestelling.id if bestelling else 0, bestelling)
        bst_bestellingen.searchTreeInsert(tree_item)

# 21. Verhoog de tijd.
tijd += 1
print("21. Verhoog de tijd.")

# 22. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload.
print("22. Verlaag de hoeveelheid werk van elke werknemer met zijn maximum workload. Indien nodig pas je de stock aan.")
for w in [werknemer, werknemer2]:
    if w and w.bezig:
        w.werk()
        if w.resterend_werk == 0 and w.huidige_bestelling is None:
            if w == werknemer2 and bestelling2:
                stock.verwijder(201, "chocoladeshot")
                stock.verwijder(202, "chocoladeshot")
                stock.verwijder(301, "honing")

# 23. Beslis of de werknemer klaar is of niet.
print("23. Beslis of de werknemer klaar is of niet. Zo ja, dan komt die terug op de stack en plaats je die bestelling in de binaire zoekboom.")
for w in [werknemer, werknemer2]:
    if w and not w.bezig and w.huidige_bestelling is None:
        stack_werknemers.push(w)
        bestelling = bestelling1 if w == werknemer else bestelling2
        tree_item = createTreeItem(bestelling.id if bestelling else 0, bestelling)
        bst_bestellingen.searchTreeInsert(tree_item)