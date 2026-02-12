# ADT Chocoladeshot
# Bevat informatie over een chocoladeshot toevoeging
# Zoeksleutel: id

class Chocoladeshot:
    def __init__(self, id, chocolade_type, vervaldatum):
        """
        Initialiseer een nieuw chocoladeshot

        :param id: Unieke identifier
        :param chocolade_type: Type chocolade (wit, melk, bruin, zwart)
        :param vervaldatum: Vervaldatum van het product
        :preconditie: chocolade_type is een van ['wit', 'melk', 'bruin', 'zwart']
        :postconditie: Een nieuw chocoladeshot is aangemaakt met prijs 1 EUR
        """
        self.id = id
        self.chocolade_type = chocolade_type
        self.vervaldatum = vervaldatum

        self.prijs = 1.0