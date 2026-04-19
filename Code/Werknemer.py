
class Werknemer:
    def __init__(self, id, voornaam, achternaam, capability):
        """initialiseren van de Werknemer
            Precondities: valide data"""
        self.id = id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.capability = capability  # aantal credits per tijdseenheid
        self.huidige_bestelling = None
        self.resterende_credits = 0
        self.key = id

    def start_bestelling(self, bestelling):
        """als er bestellingen en werknemers zijn, zullen wij deze starten."""
        if self.huidige_bestelling != None:
            raise Exception("Werknemer is al bezig met een bestelling.")
        if bestelling == None:
            raise Exception("Bestelling mag niet None zijn.")

        self.huidige_bestelling = bestelling
        self.resterende_credits = bestelling.workload

    def werk_een_tijdseenheid(self):
        """Simuleerd het voorbijgaan van 1 tijdseenheid
            preconditie:
            postconditie: stock daalt, resterende workload daalt"""
        if self.huidige_bestelling is None:
            return False

        self.resterende_credits -= self.capability

        if self.resterende_credits <= 0:
            self.resterende_credits = 0
            return True  #bestelling klaar
        return False  #nog niet klaar

    def is_bezig(self):
        """bool, checkt of werknemer nog aan het werken is."""
        return self.huidige_bestelling != None

    def __str__(self):
        """volgorde waarin wij nr werknemers zullen kijken"""
        status = "Bezig" if self.is_bezig() else "Vrij"
        return f"{self.voornaam} {self.achternaam} ({status})"

    def __sorteren__(self, other):
        """bool, checkt of een achternaam alphabetisch sneller voorkomt dan een andere."""
        return self.achternaam < other.achternaam
    #als het blijkt dat dit meer uitgebreid moet, neem die van gebruiker dan