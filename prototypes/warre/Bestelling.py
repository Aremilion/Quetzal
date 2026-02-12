# ADT Bestelling

class Bestelling:
    def __init__(self, id, gebruikersid, datum, tijd, chocolademelkid):
        self.Gebruikersid = gebruikersid
        self.Timestamp = (tijd, datum)
        self.ChocolademelkID = chocolademelkid
        self.Afgehaald = False
        self.Zoeksleutel = id

    def createBestelling(self, credits, tijdstip):
        '''
        Inputs:
        - aantal credits voor de aan te maken bestelling (als integer)
        - het tijdstip waarop de bestelling werd aangemaakt
        Precondition:
        - aantal credits moet groter zijn dan 0
        - tijdstip moet groter zijn dan 0
        Outputs:
        - geeft een nieuwe bestelling terug
        '''
        print("Bestelling succesvol aangemaakt")