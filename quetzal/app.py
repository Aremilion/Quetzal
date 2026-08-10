# ============================================================================
# APP.PY — hoofdbestand: leest een invoerscript in en simuleert de werking
# van de chocolademelk-bar tijdstip per tijdstip. Het resultaat is een
# HTML-log (één rij per tijdstip, kolommen per werknemer/bestelling/stock).
#
# SNELGIDS — zoek de bijhorende sectie-header (====) hieronder:
#   App.__init__              -> alle datastructuren aanmaken (lege staat)
#   App.run                   -> instapmethode, roept de 3 fases hieronder op
#   App.get_*                 -> geeft interne datastructuren terug (voor tests)
#   FASE 1  _verwerk_initialisatie, _maak_chocoladeshots, _maak_topping
#            -> alles VOOR "start": ingrediënten/gebruikers/werknemers inlezen
#   FASE 2  _verwerk_script
#            -> alles NA "start": instructies verzamelen per tijdstip (nog
#               niet uitvoeren)
#   FASE 3  _simuleer, _verwerk_bestel_instructie, _verwerk_stock_instructie,
#           _verwerk_progressie, _registreer_afgewerkte_bestelling
#            -> de eigenlijke simulatie, tijdstip per tijdstip
#   HTML-LOG  _generate_log_row, _bouw_html
#            -> zet de opgebouwde toestand om in de uiteindelijke HTML-tabel
#
# Overzicht van het invoerformaat (zie scenarios/*.txt voor voorbeelden):
#   Initialisatiedeel (voor "start <duur>"):
#     shot <type> <aantal> <jaar> <maand> <dag>
#     honing|marshmallow|chilipeper <aantal> <jaar> <maand> <dag>
#     gebruiker <voornaam> <achternaam> <email>
#     werknemer <voornaam> <achternaam> <workload>
#     start <duur>
#   Scriptdeel (na "start"), telkens voorafgegaan door een tijdstip <T>:
#     T bestel <email> <ingrediënt>... <jaar> <maand> <dag> <uur> <minuut>
#     T stock shot <type> <aantal> <jaar> <maand> <dag>
#     T stock honing|marshmallow|chilipeper <aantal> <jaar> <maand> <dag>
#
# Wegwijzer voor typische aanpassingen (zie ook readme.md):
#   - Nieuw invoerveld/instructie? Kijk of het VOOR of NA "start" hoort, en
#     pas FASE 1 (_verwerk_initialisatie) of FASE 3 (dispatch in _simuleer +
#     nieuwe _verwerk_..._instructie-methode) aan. _verwerk_script (fase 2)
#     hoeft bijna nooit aangepast te worden, want die is generiek.
#   - Bestellingen bewaren op gebruikers-id ipv bestelling-id:
#     zie `_registreer_afgewerkte_bestelling` hieronder.
#   - Een andere boomimplementatie (bv. AVL) voor de chocoladeshots:
#     zie SHOT_TABEL_KLASSE in quetzal/Stocks.py.
#   - Een nieuw soort item in het invoerformaat (bv. "light" chocoladeshots):
#     zie `_maak_chocoladeshots` / `_verwerk_stock_instructie` hieronder voor
#     waar de instructies geparsed worden, en quetzal/Chocoladeshot.py voor
#     het item zelf.
#   - Extra kolom(men) in de log: kopieer het werknemer-kolompatroon in
#     `_generate_log_row` (nonlocal row + traverseTable) en `_bouw_html`
#     (colspan + kopnamen via diezelfde traverseTable).
# ============================================================================

from quetzal.adt import StandaardTabel, Stack, Queue                       # welke boom/stack/queue-implementatie (zie adt.py)
from quetzal.constants import ALLE_INGREDIENT_TYPES, TOPPING_TYPES         # single source of truth voor ingrediëntnamen (zie constants.py)
from quetzal.Stocks import Stock                                           # voorraadbeheer (zie Stocks.py)
from quetzal.Prestatie import Prestatie                                    # "aantal afgewerkt"-teller per werknemer
from quetzal.Chocoladeshot import Chocoladeshot                            # Item-type: wit/melk/bruin/zwart
from quetzal.Honing import Honing                                          # Item-type: topping
from quetzal.Marshmallow import Marshmallow                                # Item-type: topping
from quetzal.Chilipeper import Chilipeper                                  # Item-type: topping
from quetzal.Gebruiker import Gebruiker                                    # domeinobject klant
from quetzal.Werknemer import Werknemer                                    # domeinobject werknemer
from quetzal.Chocolademelk import Chocolademelk                            # "korf" van ingrediënten voor 1 bestelling
from quetzal.Bestelling import Bestelling                                  # domeinobject bestelling

# ----------------------------------------------------------------------------
# TOPPING_KLASSEN — welke Item-klasse hoort bij welke topping-naam uit
# TOPPING_TYPES (constants.py). _maak_topping() gebruikt dit om het juiste
# object aan te maken zonder een if/elif per toppingnaam.
# NIEUWE TOPPING TOEVOEGEN? Voeg de naam toe aan constants.py::TOPPING_TYPES
# EN voeg hier de klasse toe (zie readme.md, sectie "Nieuw item toevoegen").
# ----------------------------------------------------------------------------
TOPPING_KLASSEN = {
    "honing": Honing,            # naam uit het invoerformaat -> klasse
    "marshmallow": Marshmallow,
    "chilipeper": Chilipeper,
}


class App:
    # ==========================================================================
    # __init__ — bouwt alle (lege) interne datastructuren op. Wordt maar 1x
    # per App-instantie opgeroepen; run() mag daarna maar 1x aangeroepen worden.
    # ==========================================================================
    def __init__(self):
        """
        Initialiseert de Quetzal applicatie.
        """
        # ID counters — elke keer een nieuw object van dat type gemaakt wordt,
        # wordt de teller eerst opgehoogd en als id gebruikt (zie _maak_* en
        # _verwerk_initialisatie hieronder). Zo krijgt elk object een unieke,
        # oplopende id, ongeacht in welke volgorde de tabellen ze bewaren.
        self._shot_id = 0          # teller voor Chocoladeshot.id
        self._topping_id = 0       # teller voor Honing/Marshmallow/Chilipeper.id
        self._gebruiker_id = 0     # teller voor Gebruiker.id
        self._werknemer_id = 0     # teller voor Werknemer.id
        self._bestelling_id = 0    # teller voor Bestelling.id (en Chocolademelk.id, ze delen dezelfde teller)

        # ADT Tabellen (Trees) — telkens StandaardTabel (zie adt.py), gevuld
        # en opgezocht via tableInsert/tableRetrieve/tableDelete/traverseTable.
        self.gebruiker_tabel = StandaardTabel()    # Zoeksleutel: email
        self.werknemer_tabel = StandaardTabel()    # Zoeksleutel: id
        self.prestatie_tabel = StandaardTabel()    # Zoeksleutel: id van werknemer
        self.bestelling_tabel = StandaardTabel()   # Zoeksleutel: id van bestelling

        # ADT Stack & Queue
        self.werknemer_stack = Stack()      # vrije werknemers, klaar om een bestelling op te pikken (LIFO)
        self.bestelling_queue = Queue()     # bestellingen die wachten op een vrije werknemer (FIFO)

        # Systeem onderdelen
        self.stock = Stock()   # alle voorraad (chocoladeshots + toppings), zie Stocks.py

    # ------------------------------------------------------------------
    # Publieke API
    # ------------------------------------------------------------------

    # ==========================================================================
    # run — INSTAPMETHODE. Voert het volledige script in 3 fases uit en geeft
    # de kant-en-klare HTML-log terug. Wordt door tests/*.py en run_parser.py
    # aangeroepen als: App().run(invoer_string).
    # ==========================================================================
    def run(self, invoer):
        """
        Voert instructies uit en genereert de log.
        """
        lines = invoer.splitlines()   # ruwe invoer -> lijst van regels (nog ongeparsed)

        # Fase 1: alles VOOR "start" (ingrediënten/gebruikers/werknemers).
        line_idx, duur = self._verwerk_initialisatie(lines)
        # Fase 2: alles NA "start", enkel verzamelen per tijdstip (nog niet uitvoeren).
        script_instructies = self._verwerk_script(lines, line_idx)
        # Fase 3: de eigenlijke simulatie, tijdstip per tijdstip -> lijst van <tr>-HTML-rijen.
        log_rows = self._simuleer(duur, script_instructies)

        # HTML-log: rijen inpakken in een volledige <table> met header.
        return self._bouw_html(log_rows)

    # --- Onderstaande get_*-methodes geven interne datastructuren terug.
    # --- Gebruikt door tests/test_project.py en tests/test_functionaliteit.py
    # --- om te checken dat de interne toestand (identiteit van het object)
    # --- niet verandert tussen vóór en na run().
    def get_werknemer_tabel(self):
        return self.werknemer_tabel

    def get_werknemer_stack(self):
        return self.werknemer_stack

    def get_bestelling_queue(self):
        return self.bestelling_queue

    def get_honing_stock_tabel(self):
        return self.stock.get_tabel("honing")   # delegeert naar Stocks.py::Stock.get_tabel

    # ------------------------------------------------------------------
    # Fase 1: initialisatiedeel van het script (voor "start")
    # ------------------------------------------------------------------

    # ==========================================================================
    # _verwerk_initialisatie — leest regel per regel alles VOOR "start" in:
    # voorraad (shot/topping-instructies), gebruikers, werknemers. Stopt zodra
    # "start <duur>" gevonden wordt.
    # HIER AANPASSEN ALS: het invoerformaat vóór "start" verandert (bv. een
    # extra veld na een bestaande instructie, of een volledig nieuwe
    # instructie die enkel bij opstart voorkomt).
    # ==========================================================================
    def _verwerk_initialisatie(self, lines):
        """
        Verwerkt het initialisatiedeel van het script (voor "start").

        :return: (line_idx, duur) - de regel-index net na de "start"-lijn,
                 en de duur van de simulatie.
        """
        line_idx = 0   # huidige regel-index in `lines`
        duur = 0        # totale duur van de simulatie (aantal tijdstappen), gezet door "start <duur>"
        while line_idx < len(lines):
            line = lines[line_idx].strip()   # spaties/newline weg
            line_idx += 1                     # alvast doorschuiven naar de volgende regel
            if not line or line.startswith('#'):
                continue                       # lege regels en commentaarregels overslaan

            parts = line.split()   # regel opsplitsen in losse woorden/tokens
            command = parts[0]      # eerste woord bepaalt welke instructie dit is

            if command == "start":
                duur = int(parts[1])   # "start <duur>" -> duur van de simulatie
                break                    # initialisatiefase is voorbij, de rest hoort bij fase 2

            if command == "shot":
                # "shot <type> <aantal> <jaar> <maand> <dag>"
                type_shot, aantal = parts[1], int(parts[2])
                datum = f"{parts[3]}-{parts[4]}-{parts[5]}"
                self._maak_chocoladeshots(type_shot, aantal, datum)
            elif command in TOPPING_TYPES:
                # "honing|marshmallow|chilipeper <aantal> <jaar> <maand> <dag>"
                # command IS hier meteen de toppingnaam zelf (zie constants.py::TOPPING_TYPES)
                aantal = int(parts[1])
                datum = f"{parts[2]}-{parts[3]}-{parts[4]}"
                self._maak_topping(command, aantal, datum)
            elif command == "gebruiker":
                # "gebruiker <voornaam> <achternaam> <email>"
                self._gebruiker_id += 1   # nieuwe, unieke interne id
                gebruiker = Gebruiker(self._gebruiker_id, parts[1], parts[2], parts[3])
                gebruiker.key = parts[3]  # email  -- expliciet herbevestigd als zoeksleutel (Gebruiker.__init__ doet dit ook al)
                self.gebruiker_tabel.tableInsert(gebruiker)   # in de BST steken, sleutel = email
            elif command == "werknemer":
                # "werknemer <voornaam> <achternaam> <workload>"
                self._werknemer_id += 1
                werknemer = Werknemer(self._werknemer_id, parts[1], parts[2], int(parts[3]))
                werknemer.key = self._werknemer_id
                self.werknemer_tabel.tableInsert(werknemer)          # opzoekbaar via id
                self.werknemer_stack.push(werknemer)                  # meteen beschikbaar (vrij) bij opstart
                self.prestatie_tabel.tableInsert(Prestatie(self._werknemer_id))  # teller op 0 voor deze werknemer

        return line_idx, duur   # line_idx wijst nu naar de regel NA "start" -> startpunt voor _verwerk_script

    # ==========================================================================
    # _maak_chocoladeshots — voegt `aantal` chocoladeshots van één kleur toe
    # aan de stock. Aanroepplekken: _verwerk_initialisatie ("shot"-instructie)
    # EN _verwerk_stock_instructie ("T stock shot ..." tijdens de simulatie).
    # ==========================================================================
    def _maak_chocoladeshots(self, chocolade_type, aantal, datum):
        """Voegt `aantal` chocoladeshots van het gegeven type toe aan de stock."""
        for _ in range(aantal):
            self._shot_id += 1   # elk exemplaar krijgt zijn eigen unieke id
            # prijs is hier hardcoded 1.0 (zie opdracht: 1 EUR per shot, ongeacht kleur)
            self.stock.voeg_toe(Chocoladeshot(self._shot_id, chocolade_type, datum, 1.0))

    # ==========================================================================
    # _maak_topping — voegt `aantal` toppings van één soort toe aan de stock,
    # via de TOPPING_KLASSEN-registry hierboven. Aanroepplekken:
    # _verwerk_initialisatie (bv. "honing ...") EN _verwerk_stock_instructie
    # ("T stock honing ..." tijdens de simulatie).
    # ==========================================================================
    def _maak_topping(self, topping_type, aantal, datum):
        """Voegt `aantal` toppings toe aan de stock, via TOPPING_KLASSEN."""
        klasse = TOPPING_KLASSEN[topping_type]   # bv. "honing" -> Honing-klasse
        for _ in range(aantal):
            self._topping_id += 1                                 # unieke id, gedeeld tussen alle topping-soorten
            self.stock.voeg_toe(klasse(self._topping_id, datum))   # elke topping-klasse kent zijn eigen vaste prijs (zie Honing.py e.a.)

    # ------------------------------------------------------------------
    # Fase 2: scriptdeel van het invoerbestand (na "start")
    # ------------------------------------------------------------------

    # ==========================================================================
    # _verwerk_script — leest de resterende regels (na "start") en groepeert
    # ze per tijdstip in een dict: {tijdstip: [(commando, argumenten), ...]}.
    # Voert NOG NIETS uit — dat gebeurt pas in _simuleer (fase 3).
    # Deze methode is GENERIEK: ze kijkt nooit naar welk commando het precies
    # is, dus een nieuwe scriptinstructie vereist HIER normaal GEEN aanpassing
    # — enkel de dispatch in _simuleer hieronder.
    # ==========================================================================
    def _verwerk_script(self, lines, line_idx):
        """
        Parseert het scriptdeel van het invoerbestand naar een dict die per
        tijdstip een lijst van (commando, argumenten) bevat.
        """
        script_instructies = {}   # {tijdstip (int): [(commando, args), ...]}
        while line_idx < len(lines):
            line = lines[line_idx].strip()
            line_idx += 1
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            t = int(parts[0])          # eerste token = tijdstip waarop deze instructie moet gebeuren
            if t not in script_instructies:
                script_instructies[t] = []                        # eerste instructie op dit tijdstip -> nieuwe lijst
            script_instructies[t].append((parts[1], parts[2:]))    # (commando, resterende argumenten) bewaren
        return script_instructies

    # ------------------------------------------------------------------
    # Fase 3: simulatie, tijdstip per tijdstip
    # ------------------------------------------------------------------

    # ==========================================================================
    # _simuleer — DE HOOFDLUS: loopt van tijdstip 0 t.e.m. duur, voert per
    # tijdstip de instructies uit (dispatch naar _verwerk_bestel_instructie /
    # _verwerk_stock_instructie), laat werknemers werken (_verwerk_progressie),
    # en bouwt telkens een log-rij op. NIEUWE SCRIPTINSTRUCTIE (na "start")
    # TOEVOEGEN? Voeg hier een `elif command == "...":` tak toe die naar een
    # nieuwe `_verwerk_..._instructie`-methode doorverwijst.
    # ==========================================================================
    def _simuleer(self, duur, script_instructies):
        """
        Voert de simulatie uit, tijdstip per tijdstip, en bouwt de loglijnen op.
        """
        log_rows = []   # verzamelt de <tr>...</tr>-HTML-string per tijdstip

        for t in range(duur + 1):             # t = 0 (startstaat) t.e.m. t = duur
            new_orders_workloads = []          # workloads van bestellingen die OP DIT tijdstip nieuw binnenkwamen (voor de "Nieuw"-kolom)

            for command, args in script_instructies.get(t, []):   # alle instructies die op dit tijdstip moeten gebeuren
                if command == "bestel":
                    self._verwerk_bestel_instructie(args, new_orders_workloads)
                elif command == "stock":
                    self._verwerk_stock_instructie(args)
                # <- een nieuwe instructie komt hier als extra elif-tak bij

            if t > 0:
                self._verwerk_progressie()    # werknemers laten werken; t=0 is de beginstaat, daar wordt nog niet gewerkt

            log_rows.append(self._generate_log_row(t, new_orders_workloads))   # huidige toestand vastleggen als log-rij

        return log_rows

    # ==========================================================================
    # _verwerk_bestel_instructie — verwerkt "T bestel <email> <ingr>... <datum>".
    # Volgorde van checks (beide kunnen de instructie doen NEGEREN, zoals de
    # opdracht vereist bij een tekort): 1) bestaat de gebruiker? 2) is er
    # voorraad? Pas hierna aan als je een EXTRA voorwaarde nodig hebt om een
    # bestelling te weigeren.
    # ==========================================================================
    def _verwerk_bestel_instructie(self, args, new_orders_workloads):
        """Verwerkt een 'bestel'-instructie op het huidige tijdstip."""
        email = args[0]                    # 1ste argument = e-mailadres van de besteller
        ingr_names = args[1:-5]            # alles tussen email en de laatste 5 (jaar maand dag uur minuut) = ingrediëntnamen
        user_res = self.gebruiker_tabel.tableRetrieve(email)   # (gebruiker, gevonden?) -- tabel-contract geeft een tuple terug
        if not user_res[1]:
            return   # onbekende gebruiker -> instructie genegeerd (geen crash)

        voorraad_oke = all(self.stock.heeft_voorraad(name) for name in ingr_names)   # elk gevraagd ingrediënt moet beschikbaar zijn
        if not voorraad_oke:
            return   # tekort aan een ingrediënt -> hele bestelling genegeerd (opdracht-eis)

        self._bestelling_id += 1                    # nieuwe unieke id, gedeeld door Bestelling én Chocolademelk
        choco = Chocolademelk(self._bestelling_id)   # "korf" die de effectief gebruikte Item-objecten gaat bevatten
        for name in ingr_names:
            choco.voeg_toe(self.stock.neem_eerste(name))   # haalt het OUDSTE item van dat type uit de stock en hangt het aan de korf
        t_str = " ".join(args[-5:])                  # laatste 5 tokens (jaar maand dag uur minuut) terug samenvoegen tot 1 string
        bestelling = Bestelling(self._bestelling_id, user_res[0].id, t_str, choco.id)   # user_res[0] = het Gebruiker-object zelf
        workload = choco.bereken_workload()           # 5 + aantal ingrediënten (zie Chocolademelk.py)
        self.bestelling_queue.enqueue((bestelling, workload))   # queue bewaart (bestelling, workload) samen als tuple
        new_orders_workloads.append(workload)         # voor de "Nieuw"-kolom van de log op dit tijdstip

    # ==========================================================================
    # _verwerk_stock_instructie — verwerkt "T stock ..." tijdens de simulatie
    # (bijvullen van voorraad, na "start"). Hergebruikt gewoon _maak_chocoladeshots
    # / _maak_topping, exact dezelfde helpers als bij de initialisatie.
    # ==========================================================================
    def _verwerk_stock_instructie(self, args):
        """Verwerkt een 'stock'-instructie op het huidige tijdstip."""
        item_type = args[0]   # "shot" (met een kleur erna) of meteen een toppingnaam
        if item_type == "shot":
            # "T stock shot <type> <aantal> <jaar> <maand> <dag>"
            subtype, aantal = args[1], int(args[2])
            datum = f"{args[3]}-{args[4]}-{args[5]}"
            self._maak_chocoladeshots(subtype, aantal, datum)
        else:
            # "T stock honing|marshmallow|chilipeper <aantal> <jaar> <maand> <dag>"
            aantal, datum = int(args[1]), f"{args[2]}-{args[3]}-{args[4]}"
            self._maak_topping(item_type, aantal, datum)

    # ==========================================================================
    # _verwerk_progressie — elke tijdstap (t > 0) opnieuw: 1) laat elke bezige
    # werknemer 1 tijdseenheid werken, 2) registreer wie klaar is en maak die
    # werknemer weer vrij (terug op de stack), 3) verdeel wachtende
    # bestellingen (queue) over vrije werknemers (stack), zolang er van beide
    # zijn. Aanroepplek: _simuleer, na de instructies van dit tijdstip.
    # ==========================================================================
    def _verwerk_progressie(self):
        """
        Laat elke bezige werknemer een tijdseenheid werken, verwerkt
        afgewerkte bestellingen, en deelt nieuwe bestellingen uit aan vrije
        werknemers.
        """
        finished_workers = []   # werknemers die deze tijdstap hun bestelling afwerken

        def work_step(worker):
            if worker.bezig:               # enkel bezige werknemers laten werken
                if worker.werk():           # Werknemer.werk() geeft True terug als de bestelling nu klaar is
                    finished_workers.append(worker)
        self.werknemer_tabel.traverseTable(work_step)   # in-order over ALLE werknemers (bezig of niet, work_step filtert zelf)

        for worker in finished_workers:
            self._registreer_afgewerkte_bestelling(worker.huidige_bestelling)   # bewaren in bestelling_tabel VOOR we hem wissen
            worker.huidige_bestelling = None            # werknemer heeft geen actieve bestelling meer
            self.werknemer_stack.push(worker)             # werknemer terug beschikbaar maken
            perf_res = self.prestatie_tabel.tableRetrieve(worker.id)   # (prestatie, gevonden?)
            if perf_res[1]:
                perf_res[0].aantal_afgewerkt += 1          # teller ophogen voor deze werknemer

        # Wachtende bestellingen uitdelen aan vrije werknemers, zolang er van
        # beide zijn (stack en queue kunnen elk leeg raken vóór de andere).
        while not self.bestelling_queue.isEmpty() and not self.werknemer_stack.isEmpty():
            worker_res = self.werknemer_stack.pop()        # (werknemer, ...) -- pop() van de stack (LIFO: laatst vrijgekomen werknemer eerst)
            bestelling_res = self.bestelling_queue.dequeue()   # ((bestelling, workload), ...) -- dequeue van de queue (FIFO: langst wachtende bestelling eerst)
            worker_res[0].ontvang_bestelling(bestelling_res[0][0], bestelling_res[0][1])   # bestelling_res[0] = (bestelling, workload) tuple

    # ==========================================================================
    # _registreer_afgewerkte_bestelling — bewaart een afgewerkte bestelling in
    # bestelling_tabel. Aanroepplek: _verwerk_progressie, telkens een
    # werknemer klaar is.
    # ==========================================================================
    def _registreer_afgewerkte_bestelling(self, bestelling):
        """
        Slaat een afgewerkte bestelling op in bestelling_tabel (op dit
        moment op bestelling-id, via Bestelling.key).

        Uitbreidingspunt: moeten bestellingen op gebruikers-id bewaard
        worden ipv bestelling-id? Dan is dit de plaats om aan te passen
        (denk eraan dat één gebruiker meerdere bestellingen kan hebben, dus
        de tabel moet dan per sleutel een lijst/keten van bestellingen
        bevatten in plaats van één bestelling).
        """
        self.bestelling_tabel.tableInsert(bestelling)   # sleutel = bestelling.key = bestelling.id

    # ------------------------------------------------------------------
    # HTML-log opbouwen
    # ------------------------------------------------------------------

    # ==========================================================================
    # _generate_log_row — bouwt ÉÉN <tr>-rij van de log op voor tijdstip `t`,
    # in exact dezelfde kolomvolgorde als de header in _bouw_html hieronder:
    # Tijdstip | Stack | (1 kolom per werknemer) | Nieuw | Queue | (1 kolom
    # per ingrediënt). EXTRA KOLOM(MEN) TOEVOEGEN? Voeg hier, ná de
    # stock-kolommen, een nieuw blok toe naar het patroon van het
    # "Werknemers"-blok hieronder (traverseTable + nonlocal row), én een
    # bijhorend blok in _bouw_html voor de kopnamen.
    # ==========================================================================
    def _generate_log_row(self, t, new_orders_workloads):
        row = f"<tr><td>{t}</td>"   # eerste kolom: het tijdstip zelf

        # --- Stack-kolom: welke werknemers staan er nu vrij op de stack,
        # getoond via hun max_workload, in stack-volgorde (top-of-stack eerst).
        stack_vals = []
        temp_stack = Stack()   # tijdelijke stack om de originele leeg te legen zonder de inhoud te verliezen
        while not self.werknemer_stack.isEmpty():
            item_res = self.werknemer_stack.pop()          # (werknemer, ...) van de ECHTE stack
            stack_vals.append(str(item_res[0].max_workload))
            temp_stack.push(item_res[0])                    # bewaren in de tijdelijke stack (in omgekeerde volgorde)
        while not temp_stack.isEmpty():
            item_res = temp_stack.pop()
            self.werknemer_stack.push(item_res[0])           # ... en terug in de originele stack zetten (oorspronkelijke volgorde hersteld)
        row += f"<td>{' '.join(reversed(stack_vals))}</td>"   # reversed: stack_vals is opgebouwd van top naar bodem, we tonen bodem->top

        # --- Werknemers: 1 kolom per werknemer (zelfde volgorde als de
        # koppen in _bouw_html, want beide lopen over dezelfde werknemer_tabel).
        def worker_log(worker):
            nonlocal row   # laat deze binnenste functie de buitenste `row`-variabele aanpassen
            perf_res = self.prestatie_tabel.tableRetrieve(worker.id)   # (prestatie, gevonden?)
            finished = perf_res[0].aantal_afgewerkt if perf_res[1] else 0
            if worker.bezig:
                val = f"{worker.resterend_werk} | {finished}"   # bezig: resterende credits + aantal afgewerkt
            else:
                val = f"- | {finished}"                          # vrij: "-" i.p.v. resterende credits
            row += f"<td>{val}</td>"
        self.werknemer_tabel.traverseTable(worker_log)   # in-order = gesorteerd op werknemer.key (id) -> stabiele, voorspelbare volgorde

        # --- Nieuw: workloads van bestellingen die OP DIT tijdstip zijn binnengekomen.
        row += f"<td>{' '.join(map(str, new_orders_workloads))}</td>"

        # --- Queue-kolom: welke bestellingen wachten er nu, getoond via hun
        # workload, in wachtvolgorde (eerst-in eerst getoond).
        queue_vals = []
        temp_queue = Queue()   # tijdelijke queue, zelfde truc als hierboven bij de stack
        while not self.bestelling_queue.isEmpty():
            item_res = self.bestelling_queue.dequeue()   # ((bestelling, workload), ...)
            queue_vals.append(str(item_res[0][1]))         # WORKLOAD  -- item_res[0] = (bestelling, workload) tuple, [1] = workload
            temp_queue.enqueue(item_res[0])
        while not temp_queue.isEmpty():
            item_res = temp_queue.dequeue()
            self.bestelling_queue.enqueue(item_res[0])       # originele queue-volgorde hersteld
        row += f"<td>{' '.join(queue_vals)}</td>"

        # Stock: één kolom per naam in ALLE_INGREDIENT_TYPES (constants.py),
        # in dezelfde volgorde als de header in _bouw_html hieronder.
        for ingr in ALLE_INGREDIENT_TYPES:
            row += f"<td>{self.stock.get_tabel(ingr).tableLength()}</td>"   # aantal stuks nog op voorraad van dit ingrediënt

        row += "</tr>\n"
        return row

    # ==========================================================================
    # _bouw_html — plakt alle log-rijen samen tot één volledige HTML-pagina
    # met dubbele header (rowspan/colspan-groepen: Werknemers | Bestellingen |
    # Stock). MOET dezelfde kolomvolgorde/-aantal gebruiken als _generate_log_row
    # hierboven, anders schuiven header en data-cellen uit elkaar.
    # ==========================================================================
    def _bouw_html(self, log_rows):
        worker_count = self.werknemer_tabel.tableLength()   # aantal werknemers -> bepaalt colspan van de "Werknemers"-groep

        # Vaste CSS voor de log-tabel (monospace, dunne randen).
        css = "<head><style>body{font-family:monospace;color:#0f172a;}table{border-collapse:collapse;}td{border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:0.8em;}tr{background-color:#f1f5f9;}th{background-color:#cbd5e1;border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:1em;}</style></head>\n"
        html = css + "<body><table>\n"
        # Stock-colspan volgt ALLE_INGREDIENT_TYPES i.p.v. een vast getal, zodat
        # een nieuw ingrediënt (toegevoegd in constants.py) hier niet ook nog
        # apart geteld moet worden.
        # Rij 1 van de dubbele header: kolomgroepen. "Werknemers" = Stack-kolom (1) + 1 kolom per werknemer.
        html += f'<tr><th rowspan="2">Tijdstip</th><th colspan="{worker_count + 1}">Werknemers</th><th colspan="2">Bestellingen</th><th colspan="{len(ALLE_INGREDIENT_TYPES)}">Stock</th></tr>\n'
        html += '<tr><th>Stack</th>'   # Rij 2: onderkoppen. Start met de Stack-kolom.

        # Onderkop per werknemer (voornaam + achternaam), zelfde volgorde als
        # de data-cellen in _generate_log_row (allebei traverseTable op werknemer_tabel).
        worker_names = []
        self.werknemer_tabel.traverseTable(lambda w: worker_names.append(f"{w.voornaam} {w.achternaam}"))
        for name in worker_names:
            html += f"<th>{name}</th>"

        html += "<th>Nieuw</th><th>Queue</th>"   # onderkoppen van de "Bestellingen"-groep
        # Kolomkoppen in dezelfde volgorde als de stock-cellen in _generate_log_row.
        for ingr in ALLE_INGREDIENT_TYPES:
            html += f"<th>{ingr}</th>"
        html += "</tr>\n"                # einde van de dubbele header
        html += "".join(log_rows)        # alle vooraf opgebouwde <tr>-rijen aan elkaar plakken
        html += "</table></body>"
        return html
