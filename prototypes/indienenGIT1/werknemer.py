class Werknemer:
    def __init__(self, id, voornaam, achternaam, capability):
        self.id = id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.capability = capability  # aantal credits per tijdseenheid
        self.huidige_bestelling = None
        self.resterende_credits = 0

    def start_bestelling(self, bestelling):
        if self.huidige_bestelling != None:
            raise Exception("Werknemer is al bezig met een bestelling.")
        if bestelling == None:
            raise Exception("Bestelling mag niet None zijn.")

        self.huidige_bestelling = bestelling
        self.resterende_credits = bestelling.workload

    def werk_een_tijdseenheid(self):
        if self.huidige_bestelling ==None:
            return

        # werknemer verwerkt credits
        self.resterende_credits -= self.capability


        if self.resterende_credits <= 0:
            self.huidige_bestelling.markeer_als_klaar()
            self.huidige_bestelling = None
            self.resterende_credits = 0 #geen negatieve achterlaten

    def is_bezig(self):
        return self.huidige_bestelling != None

    def __str__(self):
        status = "Bezig" if self.is_bezig() else "Vrij"
        return f"{self.voornaam} {self.achternaam} ({status})"

    def __sorteren__(self, other):
        return self.achternaam < other.achternaam