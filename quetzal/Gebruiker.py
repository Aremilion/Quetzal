# ============================================================================
# GEBRUIKER.PY — hier vind je: het domeinobject voor een klant van de winkel.
# Zoeksleutel (self.key) = email -> bepaalt de sorteervolgorde wanneer
# gebruiker_tabel doorlopen wordt (bv. voor een kolom per gebruiker in de log).
#
# NIEUW ATTRIBUUT PER GEBRUIKER NODIG? Voeg het hier toe als
# constructor-parameter met een default-waarde, en pas de aanroep in
# app.py::_verwerk_initialisatie (de "gebruiker"-tak) aan.
# ============================================================================

# ADT Gebruiker
# Bevat informatie over een gebruiker van het systeem
# Zoeksleutel: e-mailadres

from quetzal.Bestelling import Bestelling  # nodig voor Gebruiker.bestel() hieronder

class Gebruiker:
    def __init__(self, id, voornaam, achternaam, email):
        """
        Initialiseer een nieuwe gebruiker

        :param id: Unieke identifier
        :param voornaam: Voornaam van de gebruiker
        :param achternaam: Achternaam van de gebruiker
        :param email: E-mailadres van de gebruiker (zoek sleutel)
        :preconditie: email is niet None en bevat '@'
        :postconditie: Een nieuwe gebruiker is aangemaakt
        """
        self.id = id  # interne, oplopende numerieke id (zie App._gebruiker_id)
        self.voornaam = voornaam  # gebruikt in de log-kolomkop "Voornaam Achternaam" (zie app.py::_bouw_html, werknemer-patroon)
        self.achternaam = achternaam  # idem
        self.email = email  # e-mailadres, unieke sleutel binnen het systeem
        self.key = email  # zoeksleutel voor gebruiker_tabel (BST): bepaalt de in-order (= gesorteerde) volgorde

    # ------------------------------------------------------------------
    # bestel — bouwt een Bestelling-object voor deze gebruiker.
    # LET OP: app.py roept dit momenteel NIET aan — de echte bestelverwerking
    # (App._verwerk_bestel_instructie) maakt de Bestelling rechtstreeks aan
    # met een oplopende _bestelling_id, niet via deze methode. Deze methode
    # is dus vooral hier als voorbeeld/contract, geen actief pad.
    # ------------------------------------------------------------------
    def bestel(self, chocolademelk, tijdstip):
        """
        Plaats een bestelling voor een chocolademelk

        :param chocolademelk: Chocolademelk object dat besteld wordt
        :param tijdstip: Tijdstip van bestelling
        :return: Bestelling object
        :preconditie: chocolademelk is niet None
        :postconditie: Er is een nieuwe bestelling aangemaakt voor deze gebruiker
        """
        # # print(f"Gebruiker {self.voornaam} bestelt chocolademelk {chocolademelk.id} op tijdstip {tijdstip}")

        # Maak een echte bestelling aan!
        bestelling = Bestelling(
            id=hash(f"{self.id}{chocolademelk.id}{tijdstip}"),  # Simpele unieke ID (afgeleid, geen teller zoals in app.py)
            gebruikers_id=self.id,       # koppelt de bestelling terug naar deze gebruiker
            timestamp=str(tijdstip),      # tijdstip als string bewaard
            chocolademelk_id=chocolademelk.id  # koppelt naar de bestelde Chocolademelk
        )
        return bestelling
