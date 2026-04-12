from prototypes.imran.bst import BSTTable
from prototypes.imran.my_stack import MyStack
from prototypes.imran.my_queue import MyQueue
from quetzal.Stocks import Stock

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
        self.gebruiker_tabel = BSTTable()    # Zoeksleutel: email
        self.werknemer_tabel = BSTTable()    # Zoeksleutel: id
        self.prestatie_tabel = BSTTable()    # Zoeksleutel: id van werknemer
        self.bestelling_tabel = BSTTable()   # Zoeksleutel: id
        
        # ADT Stack & Queue
        self.werknemer_stack = MyStack()
        self.bestelling_queue = MyQueue()
        
        # Systeem onderdelen
        self.stock = Stock()

    def run(self, invoer):
        """
        Voert instructies uit en genereert de log.
        """
        from quetzal.Chocoladeshot import Chocoladeshot
        from quetzal.Honing import Honing
        from quetzal.Marshmallow import Marshmallow
        from quetzal.Chilipeper import Chilipeper
        from quetzal.Gebruiker import Gebruiker
        from quetzal.Werknemer import Werknemer
        from quetzal.Chocolademelk import Chocolademelk
        from quetzal.Bestelling import Bestelling
        
        class Performance:
            def __init__(self, w_id, count=0):
                self.key = w_id
                self.count = count

        lines = invoer.splitlines()
        script_instructions = {} # T -> list of (command, args)
        duur = 0
        
        # --- PHASE 1: INITIALIZATION ---
        line_idx = 0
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
                for _ in range(aantal):
                    self._shot_id += 1
                    self.stock.voeg_toe(Chocoladeshot(self._shot_id, type_shot, datum, 1.0))
            elif command in ["honing", "marshmallow", "chilipeper"]:
                aantal = int(parts[1])
                datum = f"{parts[2]}-{parts[3]}-{parts[4]}"
                for _ in range(aantal):
                    self._topping_id += 1
                    if command == "honing": item = Honing(self._topping_id, datum)
                    elif command == "marshmallow": item = Marshmallow(self._topping_id, datum)
                    else: item = Chilipeper(self._topping_id, datum)
                    self.stock.voeg_toe(item)
            elif command == "gebruiker":
                self._gebruiker_id += 1
                gebruiker = Gebruiker(self._gebruiker_id, parts[1], parts[2], parts[3])
                gebruiker.key = parts[3] # email
                self.gebruiker_tabel.tableInsert(gebruiker)
            elif command == "werknemer":
                self._werknemer_id += 1
                werknemer = Werknemer(self._werknemer_id, parts[1], parts[2], int(parts[3]))
                werknemer.key = self._werknemer_id
                self.werknemer_tabel.tableInsert(werknemer)
                self.werknemer_stack.push(werknemer)
                self.prestatie_tabel.tableInsert(Performance(self._werknemer_id, 0))

        # --- PHASE 2: SCRIPT PARSING ---
        while line_idx < len(lines):
            line = lines[line_idx].strip()
            line_idx += 1
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            t = int(parts[0])
            if t not in script_instructions:
                script_instructions[t] = []
            script_instructions[t].append((parts[1], parts[2:]))

        # --- PHASE 3: SIMULATION LOOP ---
        log_rows = []
        
        for t in range(duur + 1):
            new_orders_workloads = []
            
            # 1. Script instructies
            if t in script_instructions:
                for command, args in script_instructions[t]:
                    if command == "bestel":
                        email = args[0]
                        ingr_names = args[1:-5]
                        user_res = self.gebruiker_tabel.tableRetrieve(email)
                        if user_res[1]:
                            voorraad_oke = True
                            for name in ingr_names:
                                if not self.stock.heeft_voorraad(name):
                                    voorraad_oke = False
                                    break
                            
                            if voorraad_oke:
                                self._bestelling_id += 1
                                choco = Chocolademelk(self._bestelling_id) 
                                for name in ingr_names:
                                    choco.voeg_toe(self.stock.neem_eerste(name))
                                t_str = " ".join(args[-5:])
                                bestelling = Bestelling(self._bestelling_id, user_res[0].id, t_str, choco.id)
                                workload = choco.bereken_workload()
                                self.bestelling_queue.enqueue((bestelling, workload))
                                new_orders_workloads.append(workload)

                    elif command == "stock":
                        item_type = args[0]
                        if item_type == "shot":
                            subtype, aantal = args[1], int(args[2])
                            datum = f"{args[3]}-{args[4]}-{args[5]}"
                            for _ in range(aantal):
                                self._shot_id += 1
                                self.stock.voeg_toe(Chocoladeshot(self._shot_id, subtype, datum, 1.0))
                        else:
                            aantal, datum = int(args[1]), f"{args[2]}-{args[3]}-{args[4]}"
                            for _ in range(aantal):
                                self._topping_id += 1
                                if item_type == "honing": item = Honing(self._topping_id, datum)
                                elif item_type == "marshmallow": item = Marshmallow(self._topping_id, datum)
                                else: item = Chilipeper(self._topping_id, datum)
                                self.stock.voeg_toe(item)

            # 2. Progressie
            if t > 0:
                finished_workers = []
                def work_step(worker):
                    if worker.bezig:
                        if worker.werk():
                            finished_workers.append(worker)
                self.werknemer_tabel.traverseTable(work_step)
                
                for worker in finished_workers:
                    self.bestelling_tabel.tableInsert(worker.huidige_bestelling)
                    worker.huidige_bestelling = None # Clear it now
                    self.werknemer_stack.push(worker)
                    perf_res = self.prestatie_tabel.tableRetrieve(worker.id)
                    if perf_res[1]:
                        perf_res[0].count += 1
                
                while not self.bestelling_queue.isEmpty() and not self.werknemer_stack.isEmpty():
                    worker_res = self.werknemer_stack.pop()
                    bestelling_res = self.bestelling_queue.dequeue()
                    worker_res[0].ontvang_bestelling(bestelling_res[0][0], bestelling_res[0][1])

            # 3. Snapshot voor log
            log_rows.append(self._generate_log_row(t, new_orders_workloads))

        # HTML Generatie
        worker_count = self.werknemer_tabel.tableLength()
        
        css = "<head><style>body{font-family:monospace;color:#0f172a;}table{border-collapse:collapse;}td{border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:0.8em;}tr{background-color:#f1f5f9;}th{background-color:#cbd5e1;border:1px solid #0f172a;white-space:nowrap;padding:0.25em 0.5em;font-size:1em;}</style></head>\n"
        html = css + "<body><table>\n"
        html += f'<tr><th rowspan="2">Tijdstip</th><th colspan="{worker_count + 1}">Werknemers</th><th colspan="2">Bestellingen</th><th colspan="7">Stock</th></tr>\n'
        html += '<tr><th>Stack</th>'
        
        worker_names = []
        self.werknemer_tabel.traverseTable(lambda w: worker_names.append(f"{w.voornaam} {w.achternaam}"))
        for name in worker_names:
            html += f"<th>{name}</th>"
            
        html += "<th>Nieuw</th><th>Queue</th>"
        html += "<th>wit</th><th>melk</th><th>bruin</th><th>zwart</th><th>honing</th><th>marshmallow</th><th>chilipeper</th></tr>\n"
        html += "".join(log_rows)
        html += "</table></body>"
        return html

    def _generate_log_row(self, t, new_orders_workloads):
        row = f"<tr><td>{t}</td>"
        
        # Stack
        stack_vals = []
        temp_stack = MyStack()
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
            finished = perf_res[0].count if perf_res[1] else 0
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
        temp_queue = MyQueue()
        while not self.bestelling_queue.isEmpty():
            item_res = self.bestelling_queue.dequeue()
            queue_vals.append(str(item_res[0][1])) # WORKLOAD
            temp_queue.enqueue(item_res[0])
        while not temp_queue.isEmpty():
            item_res = temp_queue.dequeue()
            self.bestelling_queue.enqueue(item_res[0])
        row += f"<td>{' '.join(queue_vals)}</td>"
        
        # Stock
        for ingr in ["wit", "melk", "bruin", "zwart", "honing", "marshmallow", "chilipeper"]:
            tree = self.stock._get_tree_for_name(ingr)
            count = tree.tableLength() if tree else 0
            row += f"<td>{count}</td>"
        
        row += "</tr>\n"
        return row

    def get_werknemer_tabel(self):
        return self.werknemer_tabel

    def get_werknemer_stack(self):
        return self.werknemer_stack

    def get_bestelling_queue(self):
        return self.bestelling_queue

    def get_honing_stock_tabel(self):
        return self.stock.honing
