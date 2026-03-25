# ADT Bestelling

class Bestelling:
    def __init__(self, id, gebruikersid, chocolademelkid, timestamp, ingredienten):
        # via parameter
        self.id = id
        self.gebruikersid = gebruikersid
        self.chocolademelkid = chocolademelkid
        self.timestamp = timestamp
        self.ingredienten = ingredienten

        # niet via parameter
        self.afgehaald = False
        self.bewaard = True  # blijft altijd bewaard
        self.workload = 5 + len(ingredienten)
        self.prijs = self.__bereken_prijs()

    def __bereken_prijs(self):
        """
        Berekent de prijs van de bestelling
        :return: float
        precondition: ingredienten is een lijst
        postcondition: prijs is berekend op basis van ingredienten
        """
        prijs = 2.0  # basisprijs chocolademelk
        for ingredient in self.ingredienten:
            prijs += ingredient.prijs
        return prijs

    def get_id(self):
        """
        Geeft het id van de bestelling terug
        :return: int
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.id

    def get_gebruikersid(self):
        """
        Geeft het gebruikersid terug
        :return: int
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.gebruikersid

    def get_chocolademelkid(self):
        """
        Geeft het chocolademelkid terug
        :return: int
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.chocolademelkid

    def get_timestamp(self):
        """
        Geeft de timestamp terug
        :return: tuple (jaar, maand, dag, uur, min)
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.timestamp

    def get_prijs(self):
        """
        Geeft de prijs van de bestelling terug
        :return: float
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.prijs

    def get_workload(self):
        """
        Geeft de workload van de bestelling terug
        :return: int
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.workload

    def is_afgehaald(self):
        """
        Geeft terug of de bestelling afgehaald is
        :return: bool
        precondition: bestelling bestaat
        postcondition: None
        """
        return self.afgehaald

    def markeer_afgehaald(self):
        """
        Markeert de bestelling als afgehaald
        :return: None
        precondition: bestelling bestaat en is nog niet afgehaald
        postcondition: afgehaald is True
        """
        self.afgehaald = True