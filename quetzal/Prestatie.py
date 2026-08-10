# ============================================================================
# PRESTATIE.PY — hier vind je: een tegenhouder van "hoeveel bestellingen
# heeft deze werknemer al afgewerkt". Zoeksleutel (self.key) = werknemer_id
# (dus één Prestatie-object per werknemer, opgezocht via prestatie_tabel).
#
# Gebruikt in app.py::_generate_log_row om de "afgewerkt"-waarde te tonen
# in de werknemer-kolommen van de log ("credits | afgewerkt").
# ============================================================================

# ADT Prestatie
# Houdt bij hoeveel bestellingen een werknemer al heeft afgewerkt.
# Zoeksleutel: id van de werknemer
#
# Stond vroeger als een naamloze klasse binnenin App.run(); staat nu hier
# zoals de andere ADT's, zodat hij makkelijker terug te vinden is.

class Prestatie:
    def __init__(self, werknemer_id, aantal_afgewerkt=0):
        """
        Initialiseer een nieuwe prestatie-teller voor een werknemer

        :param werknemer_id: ID van de werknemer waarover deze prestatie gaat (zoeksleutel)
        :param aantal_afgewerkt: Aantal reeds afgewerkte bestellingen
        :postconditie: Een nieuwe prestatie-teller is aangemaakt
        """
        self.key = werknemer_id  # zoeksleutel voor prestatie_tabel (BST): matcht Werknemer.id
        self.aantal_afgewerkt = aantal_afgewerkt  # teller, wordt verhoogd in App._verwerk_progressie telkens een werknemer klaar is
