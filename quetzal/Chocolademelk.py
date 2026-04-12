# ADT Chocolademelk
# Bevat basisinformatie over een chocolademelk bestelling
# Zoeksleutel: id

class Chocolademelk:
    def __init__(self, id):
        """
        Initialiseer een nieuwe chocolademelk

        :param id: Unieke identifier voor de chocolademelk
        :preconditie: id is niet None
        :postconditie: Een nieuwe chocolademelk is aangemaakt met basisprijs 2 EUR
        """
        self.id = id

        self.basisprijs = 2.0
        self.toevoegingen = []  # Lijst van toegevoegde items (chocoladeshots, honing, etc.)

    def voeg_toe(self, item):
        """
        Voeg een toevoeging toe aan de chocolademelk

        :param item: Chocoladeshot, Honing, Marshmallow of Chilipeper object
        :preconditie: item is niet None en item heeft een geldige vervaldatum
        :postconditie: item is toegevoegd aan de lijst van toevoegingen
        """
        if item is not None:
            self.toevoegingen.append(item)

    def bereken_prijs(self):
        """
        Bereken de totale prijs van de chocolademelk

        :return: float - totale prijs (basisprijs + som van prijzen van toevoegingen)
        :postconditie: geretourneerde waarde is basisprijs + som(prijs toevoegingen)
        """
        prijs = self.basisprijs
        for item in self.toevoegingen:
            prijs += item.prijs
        return prijs

    def bereken_workload(self):
        """
        Bereken het aantal credits nodig om deze chocolademelk te maken

        :return: int - aantal credits (5 + aantal toevoegingen)
        :postconditie: 5 credits voor chocolademelk + 1 credit per toevoeging
        """
        # # print(f"Chocolademelk {self.id}: bereken workload")
        return 5 + len(self.toevoegingen)