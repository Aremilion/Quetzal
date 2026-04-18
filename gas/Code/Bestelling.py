from datetime import datetime

class Bestelling:
    def __init__(self, id, gebruiker, ingredienten, workload, prijs, jaar, maand, dag, uur, minuut):
        """initialiseren van de Bestelling
            Precondities: valide data"""
        self.id = id
        self.key = id
        self.gebruiker = gebruiker
        self.ingredienten = ingredienten
        self.workload = workload
        self.prijs = prijs
        self.timestamp = datetime(jaar, maand, dag, uur, minuut)
        self.resterende_credits = workload  # voor werknemer voortgang
        self.afgehaald = False

    def markeer_als_afgehaald(self):
        """
        Markeert de bestelling als afgehaald.

        :return: None

        Precondities:
        - bestelling is nog niet afgehaald

        Postcondities:
        - afgehaald == True
        """
        if not self.afgehaald:
            self.afgehaald = True


