# ADT Bestelling
# Bevat informatie over een bestelling
# Zoeksleutel: id

class Bestelling:
    def __init__(self, id, gebruikers_id, timestamp, chocolademelk_id):
        """
        Initialiseer een nieuwe bestelling

        :param id: Unieke identifier
        :param gebruikers_id: ID van de gebruiker die bestelde
        :param timestamp: Tijdstip en datum van bestelling
        :param chocolademelk_id: ID van de bestelde chocolademelk
        :postconditie: Een nieuwe bestelling is aangemaakt, afgehaald status = False
        """
        self.id = id
        self.gebruikers_id = gebruikers_id
        self.timestamp = timestamp
        self.chocolademelk_id = chocolademelk_id
        self.afgehaald = False

    @property
    def key(self):
        return self.id

    def markeer_afgehaald(self):
        """
        Markeer de bestelling als afgehaald
        :postconditie: self.afgehaald = True
        """
        # # print(f"Bestelling {self.id}: gemarkeerd als afgehaald")
        self.afgehaald = True

    def bereken_workload(self, chocolademelk):
        """
        Bereken de workload van deze bestelling

        :param chocolademelk: Het bijhorende Chocolademelk object
        :return: int - aantal credits nodig
        :preconditie: chocolademelk is niet None
        """
        # # print(f"Bestelling {self.id}: bereken workload")
        return chocolademelk.bereken_workload()