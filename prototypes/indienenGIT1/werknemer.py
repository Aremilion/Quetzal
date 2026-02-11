class Werknemer:
    def __init__(self, id, voornaam, achternaam, workload=0):
        self.id = id
        self.voornaam = voornaam
        self.achternaam = achternaam
        self.workload = workload

    def verwerk_bestelling(self, bestelling):
        """
        Verwerkt een bestelling en verhoogt de workload.

        :param bestelling: De bestelling die verwerkt moet worden.
        :return: True als verwerking gelukt is.

        Precondities:
        - bestelling is niet None
        - bestelling is nog niet afgehaald

        Postcondities:
        - workload is verhoogd met 1 credit
        - bestelling is gemarkeerd als afgehaald
        """

