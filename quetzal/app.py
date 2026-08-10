# App: leest een invoerscript in en simuleert de werking van de
# chocolademelk-bar tijdstip per tijdstip. Het resultaat is een HTML-log.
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
#   - Bestellingen bewaren op gebruikers-id ipv bestelling-id:
#     zie `_registreer_afgewerkte_bestelling` hieronder.
#   - Een andere boomimplementatie (bv. AVL) voor de chocoladeshots:
#     zie SHOT_TABEL_KLASSE in quetzal/Stocks.py.
#   - Een nieuw soort item in het invoerformaat (bv. "light" chocoladeshots):
#     zie `_maak_chocoladeshots` / `_verwerk_stock_instructie` hieronder voor
#     waar de instructies geparsed worden, en quetzal/Chocoladeshot.py voor
#     het item zelf.

from quetzal.adt import StandaardTabel, Stack, Queue
from quetzal.constants import ALLE_INGREDIENT_TYPES, TOPPING_TYPES
from quetzal.Stocks import Stock
from quetzal.Prestatie import Prestatie
from quetzal.Chocoladeshot import Chocoladeshot
from quetzal.Honing import Honing
from quetzal.Marshmallow import Marshmallow
from quetzal.Chilipeper import Chilipeper
from quetzal.Gebruiker import Gebruiker
from quetzal.Werknemer import Werknemer
from quetzal.Chocolademelk import Chocolademelk
from quetzal.Bestelling import Bestelling

# Welke Item-klasse hoort bij welke topping-naam uit TOPPING_TYPES
# (constants.py). _maak_topping() gebruikt dit om het juiste object aan te
# maken zonder een if/elif per toppingnaam. Nieuwe topping toevoegen? Voeg de
# naam toe aan TOPPING_TYPES en zet hier de klasse erbij (zie readme.md).
TOPPING_KLASSEN = {
    "honing": Honing,
    "marshmallow": Marshmallow,
    "chilipeper": Chilipeper,
}


class App:
    def __init__(self):
        """
        Initialiseert de Quetzal applicatie.
        """
        # ID counters
        self._shot_id = 0
        self._topping_id = 0
        self._gebruiker_id = 0
        self._werknemer_id = 0
        self._bestelling_id = 0

        # ADT Tabellen (Trees)
        self.gebruiker_tabel = StandaardTabel()    # Zoeksleutel: email
        self.werknemer_tabel = StandaardTabel()    # Zoeksleutel: id
        self.prestatie_tabel = StandaardTabel()    # Zoeksleutel: id van werknemer
        self.bestelling_tabel = StandaardTabel()   # Zoeksleutel: id van bestelling

        # ADT Stack & Queue
        self.werknemer_stack = Stack()
        self.bestelling_queue = Queue()

        # Systeem onderdelen
        self.stock = Stock()

    # ------------------------------------------------------------------
    # Publieke API
    # ------------------------------------------------------------------

    def run(self, invoer):
        """
        Voert instructies uit en genereert de log.
        """
        lines = invoer.splitlines()

        line_idx, duur = self._verwerk_initialisatie(lines)
        script_instructies = self._verwerk_script(lines, line_idx)
        log_rows = self._simuleer(duur, script_instructies)

        return self._bouw_html(log_rows)

    def get_werknemer_tabel(self):
        return self.werknemer_tabel

    def get_werknemer_stack(self):
        return self.werknemer_stack

    def get_bestelling_queue(self):
        return self.bestelling_queue

    def get_honing_stock_tabel(self):
        return self.stock.get_tabel("honing")

    # ------------------------------------------------------------------
    # Fase 1: initialisatiedeel van het script (voor "start")
    # ------------------------------------------------------------------

    def _verwerk_initialisatie(self, lines):
        """
        Verwerkt het initialisatiedeel van het script (voor "start").

        :return: (line_idx, duur) - de regel-index net na de "start"-lijn,
                 en de duur van de simulatie.
        """
        line_idx = 0
        duur = 0
        while line_idx < len(lines):
            line = lines[line_idx].strip()
            line_idx += 1
            if not line or line.startswith('#'):
                continue

            parts = line.split()
            command = parts[0]

            if command == "start":
                duur = int(parts[1])
                break

            if command == "shot":
                type_shot, aantal = parts[1], int(parts[2])
                datum = f"{parts[3]}-{parts[4]}-{parts[5]}"
                self._maak_chocoladeshots(type_shot, aantal, datum)
            elif command in TOPPING_TYPES:
                aantal = int(parts[1])
                datum = f"{parts[2]}-{parts[3]}-{parts[4]}"
                self._maak_topping(command, aantal, datum)
            elif command == "gebruiker":
                self._gebruiker_id += 1
                gebruiker = Gebruiker(self._gebruiker_id, parts[1], parts[2], parts[3])
                gebruiker.key = parts[3]  # email
                self.gebruiker_tabel.tableInsert(gebruiker)
            elif command == "werknemer":
                self._werknemer_id += 1
                werknemer = Werknemer(self._werknemer_id, parts[1], parts[2], int(parts[3]))
                werknemer.key = self._werknemer_id
                self.werknemer_tabel.tableInsert(werknemer)
                self.werknemer_stack.push(werknemer)
                self.prestatie_tabel.tableInsert(Prestatie(self._werknemer_id))

        return line_idx, duur

    def _maak_chocoladeshots(self, chocolade_type, aantal, datum):
        """Voegt `aantal` chocoladeshots van het gegeven type toe aan de stock."""
        for _ in range(aantal):
            self._shot_id += 1
            self.stock.voeg_toe(Chocoladeshot(self._shot_id, chocolade_type, datum, 1.0))

    def _maak_topping(self, topping_type, aantal, datum):
        """Voegt `aantal` toppings toe aan de stock, via TOPPING_KLASSEN."""
        klasse = TOPPING_KLASSEN[topping_type]
        for _ in range(aantal):
            self._topping_id += 1
            self.stock.voeg_toe(klasse(self._topping_id, datum))

    # ------------------------------------------------------------------
    # Fase 2: scriptdeel van het invoerbestand (na "start")
    # ------------------------------------------------------------------

    def _verwerk_script(self, lines, line_idx):
        """
        Parseert het scriptdeel van het invoerbestand naar een dict die per
        tijdstip een lijst van (commando, argumenten) bevat.
        """
        script_instructies = {}
        while line_idx < len(lines):
            line = lines[line_idx].strip()
            line_idx += 1
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            t = int(parts[0])
            if t not in script_instructies:
                script_instructies[t] = []
            script_instructies[t].append((parts[1], parts[2:]))
        return script_instructies

    # ------------------------------------------------------------------
    # Fase 3: simulatie, tijdstip per tijdstip
    # ------------------------------------------------------------------

    def _simuleer(self, duur, script_instructies):
        """
        Voert de simulatie uit, tijdstip per tijdstip, en bouwt de loglijnen op.
        """
        log_rows = []

        for t in range(duur + 1):
            new_orders_workloads = []

            for command, args in script_instructies.get(t, []):
                if command == "bestel":
                    self._verwerk_bestel_instructie(args, new_orders_workloads)
                elif command == "stock":
                    self._verwerk_stock_instructie(args)

            if t > 0:
                self._verwerk_progressie()

            log_rows.append(self._generate_log_row(t, new_orders_workloads))

        return log_rows

    def _verwerk_bestel_instructie(self, args, new_orders_workloads):
        """Verwerkt een 'bestel'-instructie op het huidige tijdstip."""
        email = args[0]
        ingr_names = args[1:-5]
        user_res = self.gebruiker_tabel.tableRetrieve(email)
        if not user_res[1]:
            return

        voorraad_oke = all(self.stock.heeft_voorraad(name) for name in ingr_names)
        if not voorraad_oke:
            return

        self._bestelling_id += 1
        choco = Chocolademelk(self._bestelling_id)
        for name in ingr_names:
            choco.voeg_toe(self.stock.neem_eerste(name))
        t_str = " ".join(args[-5:])
        bestelling = Bestelling(self._bestelling_id, user_res[0].id, t_str, choco.id)
        workload = choco.bereken_workload()
        self.bestelling_queue.enqueue((bestelling, workload))
        new_orders_workloads.append(workload)

    def _verwerk_stock_instructie(self, args):
        """Verwerkt een 'stock'-instructie op het huidige tijdstip."""
        item_type = args[0]
        if item_type == "shot":
            subtype, aantal = args[1], int(args[2])
            datum = f"{args[3]}-{args[4]}-{args[5]}"
            self._maak_chocoladeshots(subtype, aantal, datum)
        else:
            aantal, datum = int(args[1]), f"{args[2]}-{args[3]}-{args[4]}"
            self._maak_topping(item_type, aantal, datum)

    def _verwerk_progressie(self):
        """
        Laat elke bezige werknemer een tijdseenheid werken, verwerkt
        afgewerkte bestellingen, en deelt nieuwe bestellingen uit aan vrije
        werknemers.
        """
        finished_workers = []

        def work_step(worker):
            if worker.bezig:
                if worker.werk():
                    finished_workers.append(worker)
        self.werknemer_tabel.traverseTable(work_step)

        for worker in finished_workers:
            self._registreer_afgewerkte_bestelling(worker.huidige_bestelling)
            worker.huidige_bestelling = None
            self.werknemer_stack.push(worker)
            perf_res = self.prestatie_tabel.tableRetrieve(worker.id)
            if perf_res[1]:
                perf_res[0].aantal_afgewerkt += 1

        while not self.bestelling_queue.isEmpty() and not self.werknemer_stack.isEmpty():
            worker_res = self.werknemer_stack.pop()
            bestelling_res = self.bestelling_queue.dequeue()
            worker_res[0].ontvang_bestelling(bestelling_res[0][0], bestelling_res[0][1])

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
        self.bestelling_tabel.tableInsert(bestelling)

    # ------------------------------------------------------------------
    # HTML-log opbouwen
    # ------------------------------------------------------------------

    def _generate_log_row(self, t, new_orders_workloads):
        row = f"<tr><td>{t}</td>"

        # Stack
        stack_vals = []
        temp_stack = Stack()
        while not self.werknemer_stack.isEmpty():
            item_res = self.werknemer_stack.pop()
            stack_vals.append(str(item_res[0].max_workload))
            temp_stack.push(item_res[0])
        while not temp_stack.isEmpty():
            item_res = temp_stack.pop()
            self.werknemer_stack.push(item_res[0])
        row += f"<td>{' '.join(reversed(stack_vals))}</td>"

        # Werknemers
        def worker_log(worker):
            nonlocal row
            perf_res = self.prestatie_tabel.tableRetrieve(worker.id)
            finished = perf_res[0].aantal_afgewerkt if perf_res[1] else 0
            if worker.bezig:
                val = f"{worker.resterend_werk} | {finished}"
            else:
                val = f"- | {finished}"
            row += f"<td>{val}</td>"
        self.werknemer_tabel.traverseTable(worker_log)

        # Nieuw
        row += f"<td>{' '.join(map(str, new_orders_workloads))}</td>"

        # Queue
        queue_vals = []
        temp_queue = Queue()
        while not self.bestelling_queue.isEmpty():
            item_res = self.bestelling_queue.dequeue()
            queue_vals.append(str(item_res[0][1]))  # WORKLOAD
            temp_queue.enqueue(item_res[0])
        while not temp_queue.isEmpty():
            item_res = temp_queue.dequeue()
            self.bestelling_queue.enqueue(item_res[0])
        row += f"<td>{' '.join(queue_vals)}</td>"

        # Stock: één kolom per naam in ALLE_INGREDIENT_TYPES (constants.py),
        # in dezelfde volgorde als de header in _bouw_html hieronder.
        for ingr in ALLE_INGREDIENT_TYPES:
            row += f"<td>{self.stock.get_tabel(ingr).tableLength()}</td>"

        row += "</tr>\n"
        return row

    def _bouw_html(self, log_rows):
        worker_count = self.werknemer_tabel.tableLength()

        css = "<head><style>body{font-family:monospace;color:#0f172a;}table{border-collapse:collapse;}td{border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:0.8em;}tr{background-color:#f1f5f9;}th{background-color:#cbd5e1;border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:1em;}</style></head>\n"
        html = css + "<body><table>\n"
        # Stock-colspan volgt ALLE_INGREDIENT_TYPES i.p.v. een vast getal, zodat
        # een nieuw ingrediënt (toegevoegd in constants.py) hier niet ook nog
        # apart geteld moet worden.
        html += f'<tr><th rowspan="2">Tijdstip</th><th colspan="{worker_count + 1}">Werknemers</th><th colspan="2">Bestellingen</th><th colspan="{len(ALLE_INGREDIENT_TYPES)}">Stock</th></tr>\n'
        html += '<tr><th>Stack</th>'

        worker_names = []
        self.werknemer_tabel.traverseTable(lambda w: worker_names.append(f"{w.voornaam} {w.achternaam}"))
        for name in worker_names:
            html += f"<th>{name}</th>"

        html += "<th>Nieuw</th><th>Queue</th>"
        # Kolomkoppen in dezelfde volgorde als de stock-cellen in _generate_log_row.
        for ingr in ALLE_INGREDIENT_TYPES:
            html += f"<th>{ingr}</th>"
        html += "</tr>\n"
        html += "".join(log_rows)
        html += "</table></body>"
        return html
