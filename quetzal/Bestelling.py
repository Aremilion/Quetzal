# ============================================================================
# BESTELLING.PY — hier vind je: het domeinobject voor één bestelling.
# Zoeksleutel (self.key) = id. Bewaart enkel de koppelingen (gebruiker,
# chocolademelk) en timestamp/status — de inhoud (welke ingrediënten, prijs,
# workload) zit op het Chocolademelk-object (chocolademelk_id).
# ============================================================================

# ADT Bestelling
# Bevat informatie over een bestelling
# Zoeksleutel: id

class Bestelling:
    def __init__(self, id, gebruikers_id, timestamp, chocolademelk_id):
        """
        Initialiseer een nieuwe bestelling

        :param id: Unieke identifier
        :param gebruikers_id: ID van de gebruiker die bestelde
        :param timestamp: Tijdstip en datum van bestelling
        :param chocolademelk_id: ID van de bestelde chocolademelk
        :postconditie: Een nieuwe bestelling is aangemaakt, afgehaald status = False
        """
        self.id = id  # unieke, oplopende id (zie App._bestelling_id)
        self.gebruikers_id = gebruikers_id  # koppeling naar Gebruiker.id (niet het object zelf, enkel de id)
        self.timestamp = timestamp  # tijdstip + datum als string, bv. "2026 2 16 13 5"
        self.chocolademelk_id = chocolademelk_id  # koppeling naar Chocolademelk.id
        self.afgehaald = False  # of de bestelling al opgehaald is door de klant

    @property
    def key(self):
        # Zoeksleutel voor bestelling_tabel (BST): sorteert op id.
        return self.id

    # ------------------------------------------------------------------
    # markeer_afgehaald — zet de status om (momenteel nergens aangeroepen
    # vanuit app.py; beschikbaar voor een uitbreiding die "afhalen" simuleert).
    # ------------------------------------------------------------------
    def markeer_afgehaald(self):
        """
        Markeer de bestelling als afgehaald
        :postconditie: self.afgehaald = True
        """
        # # print(f"Bestelling {self.id}: gemarkeerd als afgehaald")
        self.afgehaald = True

    # ------------------------------------------------------------------
    # bereken_workload — delegeert naar Chocolademelk.bereken_workload().
    # LET OP: app.py roept in de praktijk rechtstreeks choco.bereken_workload()
    # aan (zie App._verwerk_bestel_instructie) in plaats van via deze methode.
    # ------------------------------------------------------------------
    def bereken_workload(self, chocolademelk):
        """
        Bereken de workload van deze bestelling

        :param chocolademelk: Het bijhorende Chocolademelk object
        :return: int - aantal credits nodig
        :preconditie: chocolademelk is niet None
        """
        # # print(f"Bestelling {self.id}: bereken workload")
        return chocolademelk.bereken_workload()
