class Gebruiker:
    def __init__(self, id, voornaam, achternaam, email):
        self.id = id  #niet de built-in id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.email = email
        self.bestellingen = []

    def plaats_bestelling(self, bestelling):
        if bestelling is None:
            raise Exception("Bestelling mag niet None zijn.")
        self.bestellingen.append(bestelling)  #alle bestel logica is voor bestellingen

    def annuleer_bestelling(self, bestelling):
        if bestelling in self.bestellingen:
            self.bestellingen.remove(bestelling)

    def get_bestellingen(self):
        return self.bestellingen

    def __str__(self):
        return f"{self.voornaam} {self.achternaam} ({self.email})"

    def sorteer_key(self, attribuut="achternaam"): #standaard sorteren op achternaam
        if not hasattr(self, attribuut):
            raise ValueError(f"Gebruiker heeft geen attribuut '{attribuut}'")
        return getattr(self, attribuut)

    # vb gebruik :  werknemers.sort(key=lambda w: w.sorteer_key("id"))