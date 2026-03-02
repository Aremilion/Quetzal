from datetime import datetime

class Bestelling:
    def __init__(self, id, gebruikersid, timestamp, chocolademelk_id):
        self.id = id
        self.gebruikersid = gebruikersid
        self.timestamp = timestamp
        self.chocolademelk_id = chocolademelk_id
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


