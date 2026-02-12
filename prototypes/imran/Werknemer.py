# ADT Werknemer
# Bevat informatie over een werknemer
# Zoeksleutel: id

class Werknemer:
    def __init__(self, id, voornaam, achternaam, workload):
        """
        Initialiseer een nieuwe werknemer

        :param id: Unieke identifier
        :param voornaam: Voornaam van de werknemer
        :param achternaam: Achternaam van de werknemer
        :param workload: Maximum aantal credits per tijdseenheid
        :preconditie: workload > 0
        :postconditie: Een nieuwe werknemer is aangemaakt
        """
        # Via parameters
        self.id = id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.max_workload = workload

        # Niet via parameters - runtime status
        self.resterend_werk = 0  # Resterende credits voor huidige bestelling
        self.huidige_bestelling = None  # Bestelling waar momenteel aan gewerkt wordt
        self.bezig = False  # Of de werknemer bezig is

    def ontvang_bestelling(self, bestelling, workload):
        """
        Ontvang een bestelling om te verwerken

        :param bestelling: Bestelling object
        :param workload: Totaal aantal credits voor deze bestelling
        :preconditie: bestelling is niet None, workload > 0
        :postconditie: Werknemer is bezig met deze bestelling
        """
        print(f"Werknemer {self.voornaam}: ontvang bestelling {bestelling.id} met workload {workload}")
        self.huidige_bestelling = bestelling
        self.resterend_werk = workload
        self.bezig = True

    def werk(self):
        """
        Werk een tijdseenheid

        :return: boolean - True als bestelling klaar is, anders False
        :postconditie: resterend_werk is verminderd met max_workload (maar niet onder 0)
        """
        if self.resterend_werk > 0:
            self.resterend_werk -= self.max_workload
            if self.resterend_werk < 0:
                self.resterend_werk = 0
            print(f"Werknemer {self.voornaam}: werkt, nog {self.resterend_werk} credits te gaan")

        klaar = self.resterend_werk <= 0
        if klaar:
            self.bezig = False
            print(f"Werknemer {self.voornaam}: bestelling {self.huidige_bestelling.id} klaar")
            self.huidige_bestelling = None

        return klaar