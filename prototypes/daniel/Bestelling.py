class Bestelling:
    """ Je krijgt een bestelling
        :param id: id van de bestelling,
               gebruikersid: id van de gebruiker,
               datum: data voor timestap
               tijd: tijd voor timestap
               choco_id: id van de chocolademelk
               veld: is de chocomelk afgehaald ofni
        :return None
        precondition: niks is None
        postcondition: Stock is aangepast
        """

    def __int__(self, id, gebruikersid, datum,tijd, choco_id, ingredienten):
        self.gebruikers = gebruikersid
        self.timestap = (tijd, datum)
        self.chocolademelkid = choco_id
        self.zoeksleutel = id
        self.ingredienten = ingredienten
        self.afgehaald = False
        self.workload = 5 + len(ingredienten)
        self.prijs = self.bereken_prijs(ingredienten)
        self.afgewerkt = False

    def bereken_prijs(self, ingredienten):
        prijs = 2 #basis prijs
        for i in ingredienten:
            if i in ["wit","melk","bruin","zwart"]:
                prijs += 1
            elif i == "honing":
                prijs += 0.5
            elif i == "marshmallow":
                prijs += 0.75
            elif i == "peper":
                prijs += 0.25
        return prijs

    def markeer_afgehaald(self):
        return self.afgehaald == True


    def __b_afgewerkt(self):
        """
        b_afgewerkt
        :return: None
        pre: bestelling bestaat
        post: bestelling is afgewerkt (afgehaald blijft False tenzij later opgehaald)
        """
        print("Bestelling is afgewerkt en wordt bewaard in de BST.")
        "naar main pushe"
        return self.afgewerkt == True

