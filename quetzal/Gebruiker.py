# ADT Gebruiker
# Bevat informatie over een gebruiker van het systeem
# Zoeksleutel: e-mailadres

from quetzal.Bestelling import Bestelling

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
        self.id = id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.email = email
        self.key = email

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
            id=hash(f"{self.id}{chocolademelk.id}{tijdstip}"),  # Simpele unieke ID
            gebruikers_id=self.id,
            timestamp=str(tijdstip),
            chocolademelk_id=chocolademelk.id
        )
        return bestelling