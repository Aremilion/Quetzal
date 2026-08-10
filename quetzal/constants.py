# ============================================================================
# CONSTANTS.PY — hier vind je: de lijst van alle bestaande ingrediëntnamen.
#
# Dit is de ENIGE plaats waar deze namen opgesomd staan. Alle andere code
# leest deze lijsten uit in plaats van de namen zelf te herhalen:
#   - Stocks.py            -> bouwt op basis hiervan zijn tabellen (Stock.__init__)
#   - app.py                -> herkent instructies ("is dit commando een topping?")
#                              en bouwt de stock-kolommen van de log (header + data)
#
# NIEUW INGREDIËNT TOEVOEGEN? Begin hier. Zie readme.md, sectie "Nieuw item
# toevoegen aan de winkel" voor het volledige stappenplan (dit bestand is
# daar stap 1 van).
# ============================================================================

# De 4 kleuren chocoladeshot. Er is geen aparte klasse per kleur (zie
# Chocoladeshot.py) — de kleur is gewoon een string-parameter.
CHOCOLADE_TYPES = ["wit", "melk", "bruin", "zwart"]

# De 3 toppings. Elke naam hier moet een bijhorende klasse hebben in
# app.py::TOPPING_KLASSEN (zie app.py, bovenaan het bestand) zodat de
# instructie-verwerking weet welk Item-object aangemaakt moet worden.
TOPPING_TYPES = ["honing", "marshmallow", "chilipeper"]

# Alle ingrediënten samen, in de volgorde waarin ze als kolom in de log
# verschijnen (eerst de 4 chocoladekleuren, dan de 3 toppings). Verander de
# volgorde hier en de kolomvolgorde in de log verandert automatisch mee.
ALLE_INGREDIENT_TYPES = CHOCOLADE_TYPES + TOPPING_TYPES
