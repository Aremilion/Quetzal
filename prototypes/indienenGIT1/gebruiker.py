class Gebruiker:
    def __init__(self, email, voornaam,achternaam,id):
        self.zoeksleutel = email
        self.voornaam = voornaam
        self.achternaam= achternaam
        self.id = id


    def bestel(self, chocomelk, stocks):
        """
        Bestelt een chocolademelk.

        :param chocomelk: De chocolademelk die besteld wordt.
        :param stocks: Het stocks object voor voorraadbeheer.
        :return: True als bestelling gelukt is.

        Precondities:
        - chocomelk is niet None
        - stocks is niet None
        - alle ingrediënten van chocomelk zijn op voorraad

        Postcondities:
        - stock is verminderd volgens ingrediënten
        - bestelling is aangemaakt
        """
        if chocomelk is None or stocks is None:
            return False

        return stocks.verlaag_stock(chocomelk)
