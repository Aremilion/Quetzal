"""
!DE CODE IN DIT BESTAND MOET AANGEPAST WORDEN!

De App klasse bestuurt het systeem en dient als het ingangspunt voor het uitvoeren van instructies.
De App.run() methode voert een script met instructies uit en genereert de log.
De App.get_*() methodes geven toegang tot interne datastructuren zoals de werknemer stack en bestelling queue.

Noot: App.run() zal hoogstens één keer uitgevoerd worden. Voor elke invoer wordt een nieuw App object aangemaakt.
Noot: Na het aanmaken van een App object, mogen de interne datastructuren niet overschreven worden.
      Het moeten altijd dezelfde objecten zijn (zowel voor als na het uitvoeren van een script).
"""
from opdracht.Code.BST import BSTTable
from opdracht.Code.Bestelling import Bestelling
from opdracht.Code.Gebruiker import Gebruiker
from opdracht.Code.MyStack import MyStack
from opdracht.Code.MyQueue import MyQueue
from opdracht.Code.Chocoladeshot import Chocoladeshot
from opdracht.Code.Honing import Honing
from opdracht.Code.Werknemer import Werknemer
from opdracht.Code.Marshmallow import Marshmallow
from opdracht.Code.Chilipeper import Chilipeper
from opdracht.Code.Stock import Stocks




class App:
    def __init__(self):
        """initialiseren van de ADTs en ID tellers."""
        self._gebruiker_tabel = BSTTable()
        self._werknemer_tabel = BSTTable()
        self._prestatie_tabel = BSTTable()
        self._werknemer_stack = MyStack()
        self._bestelling_queue = MyQueue()
        self._bestelling_tabel = BSTTable()
        self._stocks = Stocks()              # bevat 7 tabellen (wit, melk, bruin, zwart, honing, marshmallow, chilipeper)




        self._log_rijen = []

        # ID tellers
        self._shot_id = 0
        self._topping_id = 0
        self._gebruiker_id = 0
        self._werknemer_id = 0
        self._bestelling_id = 0

    def _log_tijdstip(self, t, nieuwe_bestellingen):
        # stack opslaan
        """"""
        stack = []
        tijdelijk = []
        while not self._werknemer_stack.isEmpty():  #als er werkenemers zijn
            w, _ = self._werknemer_stack.pop()
            tijdelijk.append(w)      #alle werknemers in een lijst, TopOfStack is last
        for w in reversed(tijdelijk):  #TopOfStack is eerst
            stack.append(w.capability)  #Stack(lijst) bevat nu alle werknemer capabiity
            self._werknemer_stack.push(w)  #herstel werknemerstack

        # werknemer toestand opslaan
        werknemers = {}
        for w in self._werknemer_tabel.inorder():  #voor elke werknemer
            prestatie, _ = self._prestatie_tabel.tableRetrieve(w.key)
            werknemers[w.key] = {
                'credits': w.resterende_credits if w.is_bezig() else "-", #aantal credits nog bezig
                'afgewerkt': prestatie.aantal_afgewerkt    #bool
            }

        # queue opslaan
        queue = []
        tijdelijk = []
        while not self._bestelling_queue.isEmpty():  #als er een queue is
            b, _ = self._bestelling_queue.dequeue()
            tijdelijk.append(b)
        for b in tijdelijk:
            queue.append(b.workload)   #queue(lijst) bevat nu alle workload
            self._bestelling_queue.enqueue(b)  #echte queue is hersteld

        # stock opslaan
        stock = {}
        for soort in ['wit', 'melk', 'bruin', 'zwart', 'honing', 'marshmallow', 'chilipeper']:
            stock[soort] = self._stocks.aantal(soort)  #vul dictionary

        self._log_rijen.append({
            'tijdstip': t,   #rij tijdstip
            'nieuwe_bestellingen': [b.workload for b in nieuwe_bestellingen], #workload van de nieuwe bestellingen
            'stack': stack,
            'werknemers': werknemers,
            'queue': queue,
            'stock': stock
        })

    def _genereer_log(self):
        werknemers = self._werknemer_tabel.inorder()

        css = "<head><style>body{font-family:monospace;color:#0f172a;}table{border-collapse:collapse;}td{border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:0.8em;}tr{background-color:#f1f5f9;}th{background-color:#cbd5e1;border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:1em;}</style></head>\n"
        html = css + "<body><table>\n"

        # dubbele header
        html += f"<tr><th rowspan=\"2\">Tijdstip</th><th colspan=\"2\">Werknemers</th><th colspan=\"2\">Bestellingen</th><th colspan=\"7\">Stock</th></tr>\n"
        html += "<tr><th>Stack</th>"
        for w in werknemers:
            html += f"<th>{w.voornaam} {w.achternaam}</th>"
        html += "<th>Nieuw</th><th>Queue</th>"
        html += "<th>wit</th><th>melk</th><th>bruin</th><th>zwart</th><th>honing</th><th>marshmallow</th><th>chilipeper</th></tr>\n"

        for rij in self._log_rijen:
            html += "<tr>"
            html += f"<td>{rij['tijdstip']}</td>"
            html += f"<td>{' '.join(str(c) for c in rij['stack'])}</td>"

            for w in werknemers:
                credits = rij['werknemers'][w.key]['credits']
                afgewerkt = rij['werknemers'][w.key]['afgewerkt']
                html += f"<td>{credits} | {afgewerkt}</td>"

            html += f"<td>{' '.join(str(w) for w in rij['nieuwe_bestellingen'])}</td>"
            html += f"<td>{' '.join(str(w) for w in rij['queue'])}</td>"

            for soort in ['wit', 'melk', 'bruin', 'zwart', 'honing', 'marshmallow', 'chilipeper']:
                html += f"<td>{rij['stock'][soort]}</td>"

            html += "</tr>\n"

        html += "</table></body>"
        return html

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
        lines = invoer.splitlines()  # knipt grote string in losse lijnen
        # dict vr instructies
        instrucies = {}
        duur = 0
        # 2 fases ini en script
        fase = "initialisatie"



        for line in lines:
            line = line.strip()  # delete spaties en newlines
            if not line or line.startswith('#'):
                continue
            parts = line.split()  # elk woord is apart
            keyword = parts[0]  # welk instructie is bv. shots, gebruiker enz.

            if fase == "initialisatie":
                if keyword == 'shot':
                    soort = parts[1]
                    aantal = int(parts[2])
                    vervaldatum = (int(parts[3]), int(parts[4]), int(parts[5]))
                    for x in range(aantal):
                        self._shot_id += 1
                        shot = Chocoladeshot(self._shot_id, soort, vervaldatum)
                        self._stocks.voeg_item_toe(shot, soort)

                elif keyword in ('honing', 'marshmallow', 'chilipeper'):
                    soort = parts[0]
                    aantal = int(parts[1])
                    vervaldatum = (int(parts[2]), int(parts[3]), int(parts[4]))
                    for x in range(aantal):
                        self._topping_id += 1
                        if soort == 'honing':
                            item = Honing(self._topping_id, vervaldatum)
                        elif soort == 'marshmallow':
                            item = Marshmallow(self._topping_id, vervaldatum)
                        else:
                            item = Chilipeper(self._topping_id, vervaldatum)
                        self._stocks.voeg_item_toe(item, soort)

                elif keyword == 'gebruiker':
                    self._gebruiker_id += 1
                    gebruiker = Gebruiker(self._gebruiker_id,parts[1],parts[2],parts[3])
                    self._gebruiker_tabel.tableInsert(gebruiker)

                elif keyword == 'werknemer':
                    self._werknemer_id += 1
                    werknemer = Werknemer(self._werknemer_id,parts[1], parts[2],int(parts[3]))
                    self._werknemer_tabel.tableInsert(werknemer)
                    self._werknemer_stack.push(werknemer) #werknemer beschikbaar maken

                    from opdracht.Code.Prestatie import Prestatie  # of hoe jouw klasse heet
                    prestatie = Prestatie(werknemer.key)
                    self._prestatie_tabel.tableInsert(prestatie)
                #start
                elif keyword == 'start':
                    duur = int(parts[1])
                    fase = "script"

            elif fase == "script":
                tijdstip = int(parts[0])
                actie = parts[1] # bestel of stock

                if tijdstip not in instrucies:
                    instrucies[tijdstip] = []

                if actie == 'bestel':
                    # "1 bestel john@doe.com melk honing 2024 5 1 11 30"
                    email = parts[2]
                    start_datum = len(parts)-5
                    ingredienten = parts[3:start_datum]
                    jaar = int(parts[start_datum])
                    maand = int(parts[start_datum + 1])
                    dag = int(parts[start_datum + 2])
                    uur = int(parts[start_datum + 3])
                    minuut = int(parts[start_datum + 4])

                    instrucies[tijdstip].append({'type': 'bestel', 'email':email,'ingredienten': ingredienten, 'jaar':jaar,'maand':maand,'dag':dag,'uur':uur,'minuut':minuut})

                elif actie == 'stock':
                    soort_type = parts[2]
                    # "3 stock shot melk 4 2030 5 1"
                    # "3 stock honing 4 2030 5 1"
                    if soort_type == 'shot':
                        soort = parts[3]
                        aantal = int(parts[4])
                        vervaldatum = (int(parts[5]),int(parts[6]), int(parts[7]))
                    else:
                        soort = soort_type
                        aantal = int(parts[3])
                        vervaldatum = (int(parts[4]),int(parts[5]), int(parts[6]))

                    instrucies[tijdstip].append({'type': 'stock', 'soort':soort, 'aantal':aantal,'vervaldatum': vervaldatum})
        self._log_tijdstip(0, [])
        #simulatie
        for t in range(1, duur+1):
            nieuwe_bestteling = []

            if t in instrucies:
                for instr in instrucies[t]:
                    if instr['type'] == 'bestel':
                        gebruiker, gevonden = self._gebruiker_tabel.tableRetrieve(instr['email'])
                        if not gevonden:
                            continue
                        voldoende = all(self._stocks.is_beschikbaar(ing)
                                        for ing in instr['ingredienten'])
                        if not voldoende:
                            continue

                        gebruikt_ingr = []
                        for ing in instr['ingredienten']:
                            item = self._stocks.verwijder_item(ing)
                            gebruikt_ingr.append(item)

                        #bereken workload en prijs
                        workload = 5 + len(instr['ingredienten'])
                        prijs = 2 + sum(i.prijs for i in gebruikt_ingr)

                        #bestelling maken en toevoegen ana queue
                        self._bestelling_id +=1
                        bestelling = Bestelling(self._bestelling_id, gebruiker, gebruikt_ingr,workload, prijs,instr['jaar'], instr['maand'], instr['dag'], instr['uur'], instr['minuut'] )
                        self._bestelling_queue.enqueue(bestelling)
                        nieuwe_bestteling.append(bestelling)

                    elif instr['type'] == 'stock':
                        #ingr toevoegen aan stock
                        soort = instr['soort']
                        for x in range(instr['aantal']):
                            if soort in ('wit','melk','zwart','bruin'):
                                self._shot_id +=1
                                item = Chocoladeshot(self._shot_id, soort, instr['vervaldatum'])
                            elif soort == 'honing':
                                self._topping_id += 1
                                item = Honing(self._topping_id, instr['vervaldatum'])
                            elif soort == 'marshmallow':
                                self._topping_id += 1
                                item = Marshmallow(self._topping_id, instr['vervaldatum'])
                            else:
                                self._topping_id += 1
                                item = Chilipeper(self._topping_id, instr['vervaldatum'])
                            self._stocks.voeg_item_toe(item, soort)

            for werknemer in self._werknemer_tabel.inorder():
                if werknemer.is_bezig():
                    klaar = werknemer.werk_een_tijdseenheid()
                    if klaar:
                        self._bestelling_tabel.tableInsert(werknemer.huidige_bestelling)
                        prestatie, _ = self._prestatie_tabel.tableRetrieve(werknemer.key)
                        prestatie.aantal_afgewerkt += 1
                        werknemer.huidige_bestelling = None
                        self._werknemer_stack.push(werknemer)

            while not self._werknemer_stack.isEmpty() and not self._bestelling_queue.isEmpty():
                werknemer, _ = self._werknemer_stack.pop()  #unpack
                bestelling, _ = self._bestelling_queue.dequeue()  #unpack
                werknemer.start_bestelling(bestelling)

            self._log_tijdstip(t, nieuwe_bestteling)

        return self._genereer_log()







        if not invoer.strip():
            return ""
        raise NotImplementedError

    def get_werknemer_tabel(self):
        """
        Geeft de werknemer tabel.

        :return: De tabel waarin de werknemers bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        return self._werknemer_tabel

    def get_werknemer_stack(self):
        """
        Geeft de werknemer stack.

        :return: De stack waarin de werknemers klaar staan om te werken.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        return self._werknemer_stack
    def get_bestelling_queue(self):
        """
        Geeft de bestelling queue.

        :return: De queue waarin wachtende bestellingen bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        return self._bestelling_queue

    def get_honing_stock_tabel(self):
        """
        Geeft de honing stock tabel.

        :return: De tabel waarin de honing porties bewaard worden.

        Preconditie: Het systeem is geïnitialiseerd (App.__init__() is uitgevoerd).
        Postconditie: Geeft altijd hetzelfde object terug.
        """
        return self._honing_stock
