# ADT Chocoladeshot
# Bevat informatie over een chocoladeshot toevoeging
# Zoeksleutel: id

from quetzal.Item import Item

class Chocoladeshot(Item):
    def __init__(self, id, chocolade_type, vervaldatum, prijs):
        """
        Initialiseer een nieuw chocoladeshot

        :param id: Unieke identifier
        :param chocolade_type: Type chocolade (wit, melk, bruin, zwart)
        :param vervaldatum: Vervaldatum van het product
        :preconditie: chocolade_type is een van ['wit', 'melk', 'bruin', 'zwart']
        :postconditie: Een nieuw chocoladeshot is aangemaakt met prijs 1 EUR

        Uitbreidingspunt: voor "light" chocoladeshots (enkel toegelaten bij
        chocolade_type 'wit' of 'melk') zou je hier een extra parameter
        (bv. `light: bool`) en een validatie op chocolade_type toevoegen.
        """
        super().__init__(id, vervaldatum, prijs)
        self.chocolade_type = chocolade_type