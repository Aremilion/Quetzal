class Gebruiker:
    def __init__(self, id, voornaam, achternaam, email):
        """initialiseren van de Gebruiker
            Precondities: valide data"""
        self.id = id  #niet de built-in id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.email = email
        self.bestellingen = []
        self.key = email

    def plaats_bestelling(self, bestelling):
        """Bestelling toevoegen aan self.bestellingen
            Precondities: valide data
            Postconditie:  gevulde lijst"""
        if bestelling is None:
            raise Exception("Bestelling mag niet None zijn.")
        self.bestellingen.append(bestelling)  #alle bestel logica is voor bestellingen

    def annuleer_bestelling(self, bestelling):
        """annuleren van de Bestelling
            Precondities: valide data
            Postcondities: bestelling is verwijderd uit de lijst."""
        if bestelling in self.bestellingen:
            self.bestellingen.remove(bestelling)

    def get_bestellingen(self):
        """teruggeven van de lijst met bestellingen."""
        return self.bestellingen

    def __str__(self):
        """volgorde waarin wij een klant bekijken."""
        return f"{self.voornaam} {self.achternaam} ({self.email})"

    def sorteer_key(self, attribuut="achternaam"):
        """functie die een key maakt op basis van waar we kunnen sorteren.Standaard achternaam"""
        #standaard sorteren op achternaam
        if not hasattr(self, attribuut):
            raise ValueError(f"Gebruiker heeft geen attribuut '{attribuut}'")
        return getattr(self, attribuut)

    # vb gebruik :  werknemers.sort(key=lambda w: w.sorteer_key("id"))