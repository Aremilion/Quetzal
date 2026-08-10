# Namen van de ingrediënten zoals ze in het invoerformaat (scenario's) en in
# de log gebruikt worden. Op een paar plaatsen (Stocks.py, app.py) werd
# vroeger dezelfde lijst van namen apart getypt; die staat nu hier op één
# plaats zodat een nieuw ingrediënt (of een aanpassing van de bestaande
# namen) makkelijker terug te vinden en te wijzigen is.

CHOCOLADE_TYPES = ["wit", "melk", "bruin", "zwart"]
TOPPING_TYPES = ["honing", "marshmallow", "chilipeper"]
ALLE_INGREDIENT_TYPES = CHOCOLADE_TYPES + TOPPING_TYPES
