# ADT Gebruiker

class Gebruiker:
    def __init__(self, id, voornaam, achternaam, email):
        self.Voornaam = voornaam
        self.Achternaam = achternaam
        self.Email = email
        self.Zoeksleutel = id

    def createGebruiker(self, naam):
        '''
        Inputs:
        - een naam voor de gebruiker
        Precondition:
        - naam is not None
        Outputs:
        - een nieuwe gebruiker
        '''
        print("Nieuwe gebruiker succesvol aangemaakt.")