class Prestatie:
    def __init__(self, werknemer_key):
        """initialiseren van de Prestatie
            Precondities: valide data"""
        self.key = werknemer_key
        self.aantal_afgewerkt = 0