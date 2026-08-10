# ============================================================================
# WERKNEMER.PY — hier vind je: het domeinobject voor een werknemer die
# bestellingen afwerkt. Zoeksleutel (self.key) = id.
#
# Dit is ook het PATROON voor de werknemer-kolommen in de log (zie app.py::
# _generate_log_row / _bouw_html, ze lopen over werknemer_tabel.traverseTable).
# ============================================================================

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
        self.id = id  # interne, oplopende numerieke id (zie App._werknemer_id)
        self.voornaam = voornaam  # gebruikt in de log-kolomkop "Voornaam Achternaam"
        self.achternaam = achternaam  # idem
        self.max_workload = workload  # credits die deze werknemer per tijdseenheid kan afwerken (self.capability in oudere versie); ook getoond in de Stack-kolom van de log
        self.key = id  # zoeksleutel voor werknemer_tabel (BST): sorteert op id

        self.resterend_werk = 0  # resterende credits voor de huidige bestelling; 0 = niets te doen
        self.huidige_bestelling = None  # Bestelling waar momenteel aan gewerkt wordt (of None)
        self.bezig = False  # of de werknemer bezig is; wordt gebruikt in app.py::_verwerk_progressie / _generate_log_row

    # ------------------------------------------------------------------
    # ontvang_bestelling — een vrije werknemer koppelen aan een nieuwe
    # bestelling. Aanroepplek: App._verwerk_progressie, wanneer een
    # werknemer van de stack gehaald wordt en een bestelling van de queue.
    # ------------------------------------------------------------------
    def ontvang_bestelling(self, bestelling, workload):
        """
        Ontvang een bestelling om te verwerken

        :param bestelling: Bestelling object
        :param workload: Totaal aantal credits voor deze bestelling
        :preconditie: bestelling is niet None, workload > 0
        :postconditie: Werknemer is bezig met deze bestelling
        """
        # # print(f"Werknemer {self.voornaam}: ontvang bestelling {bestelling.id} met workload {workload}")
        self.huidige_bestelling = bestelling  # onthouden welke bestelling dit is (nodig om ze later te registreren als afgewerkt)
        self.resterend_werk = workload         # startwaarde = volledige workload van de bestelling
        self.bezig = True                       # werknemer telt nu niet meer als "vrij"

    # ------------------------------------------------------------------
    # werk — laat de werknemer één tijdseenheid werken aan zijn huidige
    # bestelling. Aanroepplek: App._verwerk_progressie, elke tijdstap,
    # voor elke werknemer die bezig is (werknemer_tabel.traverseTable).
    # ------------------------------------------------------------------
    def werk(self):
        """
        Werk een tijdseenheid

        :return: boolean - True als bestelling klaar is, anders False
        :postconditie: resterend_werk is verminderd met max_workload (maar niet onder 0)
        """
        if self.resterend_werk > 0:
            self.resterend_werk -= self.max_workload  # één tijdseenheid werk verrichten
            if self.resterend_werk < 0:
                self.resterend_werk = 0                # niet negatief laten worden (enkel voor nette weergave/logica)
            # # print(f"Werknemer {self.voornaam}: werkt, nog {self.resterend_werk} credits te gaan")

        klaar = self.resterend_werk <= 0  # klaar zodra alle credits opgebruikt zijn
        if klaar:
            self.bezig = False  # werknemer wordt weer "vrij" (huidige_bestelling laten staan tot App hem oppikt)
            # self.huidige_bestelling = None  # REMOVED: let the App take it before clearing
            # -> App._verwerk_progressie leest huidige_bestelling uit vóór hij hem wist
            #    (voor _registreer_afgewerkte_bestelling); daarom wordt hij hier niet leeggemaakt.

        return klaar  # True = App mag deze werknemer als vrij beschouwen en de bestelling afronden
