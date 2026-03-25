"""
!DE CODE IN DIT BESTAND MOET AANGEPAST WORDEN!

De App klasse bestuurt het systeem en dient als het ingangspunt voor het uitvoeren van instructies.
De App.run() methode voert een script met instructies uit en genereert de log.
De App.get_*() methodes geven toegang tot interne datastructuren zoals de werknemer stack en bestelling queue.

Noot: App.run() zal hoogstens één keer uitgevoerd worden. Voor elke invoer wordt een nieuw App object aangemaakt.
Noot: Na het aanmaken van een App object, mogen de interne datastructuren niet overschreven worden.
      Het moeten altijd dezelfde objecten zijn (zowel voor als na het uitvoeren van een script).
"""
from prototypes.daniel import Chocoladeshot

class App:
    def __init__(self):
        """
        Initialiseert de Quetzal applicatie.

        Preconditie: Geen.
        Postconditie: Instructies kunnen nu uitgevoerd worden met App.run().
        Postconditie: De interne datastructuren zijn aangemaakt en kunnen opgevraagd worden met App.get_*().
        """
        raise NotImplementedError

    def run(self, invoer):
        """
        Voert instructies uit en genereert de log.
        Zie Sectie 11 in de opdracht voor het invoer- en uitvoerformaat.

        :param invoer: Een string met de instructies.
        :return: Een string met de log

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Preconditie: Dit is de eerste keer dat App.run() uitgevoerd wordt.
        Preconditie: De invoer volgt het invoerformaat.
        Postconditie: De uitvoer volgt het uitvoerformaat.
        Postconditie: De interne datastructuren zijn aangepast en geven de toestand weer op het einde van de simulatie,
                      maar ze zijn niet overschreven en het zijn nog steeds dezelfde objecten.
        """
        lines = invoer.splitlines() # knipt grote string in losse lijnen
        #dict vr instructies
        instrucies = {}
        duur = 0
        # 2 fases ini en script
        fase = "initialisatie"
        for line in lines:
            line = line.strip() #delete spaties en newlines
            if not line or line.startswith('#'):
                continue
            parts = line.split() #elk woord is apart
            keyword = parts[0] #welk instructie is bv. shots, gebruiker enz.

            if fase == "initialisatie":
                if keyword == "Chocoladeshot":
                    soort = parts[1] #wit, bruin, zwart, melk
                    aantal = int(parts[2]) #split is string zet om nr int
                    #vervaldatum
                    jaar = int(parts[3])
                    maand = int(parts[4])
                    dag = int(parts[5])

                    for x in range(aantal):
                        shot = Chocoladeshot(soort, jaar, maand, dag)




        raise NotImplementedError


    def get_werknemer_tabel(self):
        """
        Geeft de werknemer tabel.

        :return: De tabel waarin de werknemers bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        raise NotImplementedError

    def get_werknemer_stack(self):
        """
        Geeft de werknemer stack.

        :return: De stack waarin de werknemers klaar staan om te werken.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        raise NotImplementedError

    def get_bestelling_queue(self):
        """
        Geeft de bestelling queue.

        :return: De queue waarin wachtende bestellingen bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        raise NotImplementedError

    def get_honing_stock_tabel(self):
        """
        Geeft de honing stock tabel.

        :return: De tabel waarin de honing porties bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        raise NotImplementedError
