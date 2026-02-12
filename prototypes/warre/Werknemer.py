# ADT Werknemer

class Werknemer:
    def __init__(self, id, voornaam, achternaam, workload):
        self.Voornaam = voornaam
        self.Achternaam = achternaam
        self.Workload = workload
        self.Zoeksleutel = id

    def createWerknemer(self, credits):
        '''
        Inputs:
        - aantal credits voor de aan te maken werknemer (als integer)
        Precondition:
        - aantal credits moet groter zijn dan 0
        Outputs:
        - geeft een nieuwe werknemer terug
        '''
        print("Werknemer succesvol aangemaakt")

    def addWorkload(self, workload):
        '''
        Inputs:
        - workload van de bestelling die de werknemer maakt (als integer)
        Precondition:
        - workload moet groter zijn dan 0
        Outputs:
        - Niets, voegt de workload toe aan de werknemer
        '''
        print("Workload succesvol toegevoegd aan werknemer")

    def getCredits(self, werknemer):
        '''
        Inputs:
        - een werknemer
        Precondition:
        - werknemer is not None
        Outputs:
        - aantal credits van de werknemer, uitgedrukt als integer
        '''
        print("Credits van de werknemer succesvol opgehaald.")

    def getWorkload(self, werknemer):
        '''
        Inputs:
        - een werknemer
        Precondition:
        - werknemer is not None
        Outputs:
        - huidige workload van de werknemer, uitgedrukt als integer
        '''
        print("Workload van de werknemer succesvol opgehaald.")

    def setWorkload(self, workload, werknemer):
        '''
        Inputs:
        - een workload
        - een werknemer
        Precondition:
        - werknemer is not None
        - workload is groter dan 0
        Outputs:
        - Niets, vervangt de workload van de werknemer door de meegegeven workload
        '''
        print("Workload van de werknemer succesvol aangepast.")