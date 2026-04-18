class Chocoladeshot:
    def __init__(self, id, type,vervaldatum):
        """initialiseren van de Chocoladeshot
            Precondities: valide data"""
        self.key = id
        self.type = type  # wit, melk, bruin, zwart
        self.prijs=1.00
        self.vervaldatum=vervaldatum
        


    def gebruik(self):
        """
        Markeert de chocoladeshot als gebruikt.

        :return: True

        Precondities:
        - shot bestaat(juist type)

        Postcondities:
        - shot wordt beschouwd als verbruikt
        """
        return True
