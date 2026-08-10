# Namen van de ingrediënten zoals ze in het invoerformaat (scenario's) en in
# de log gebruikt worden. Dit is de ENIGE plaats waar deze namen opgesomd
# staan: Stocks.py bouwt hierop zijn tabellen, en app.py bouwt hierop zowel
# de instructie-herkenning ("is dit commando een topping?") als de
# stock-kolommen van de log (header én data, in dezelfde volgorde).
#
# Nieuw ingrediënt toevoegen? Zie readme.md, sectie "Nieuw item toevoegen
# aan de winkel" voor het volledige stappenplan (dit bestand is stap 1).

CHOCOLADE_TYPES = ["wit", "melk", "bruin", "zwart"]
TOPPING_TYPES = ["honing", "marshmallow", "chilipeper"]

# Volgorde hier = volgorde van de stock-kolommen in de log.
ALLE_INGREDIENT_TYPES = CHOCOLADE_TYPES + TOPPING_TYPES
