class Item:
    def __init__(self, id, vervaldatum, prijs):
        self.id = id
        self.vervaldatum = vervaldatum
        self.prijs = prijs

    @property
    def key(self):
        return self.id
