# quetzal — architectuur & uitbreidingsgids

Dit is de uitgewerkte implementatie van de chocolademelk-bar simulatie
(zie `scenarios/*.txt` voor voorbeeldinvoer). Deze readme is bedoeld als
oefengids voor examenvragen: hij legt uit hoe het systeem in elkaar zit, en
werkt twee typische vraagtypes volledig uit stap voor stap — als je op het
examen een gelijkaardige vraag krijgt, kun je dit stappenplan hergebruiken.

> Deze readme (en de code erin) is enkel voor jou om vooraf mee te oefenen —
> ze staat expres niet als comments in de codebase zelf, zodat de code op
> het examen niet zomaar het antwoord voorkauwt.

## 1. Architectuuroverzicht

| Bestand | Verantwoordelijkheid |
|---|---|
| `app.py` | Orchestreert alles: leest het script in 2 fases (initialisatie / script), simuleert tijdstip per tijdstip, bouwt de HTML-log. |
| `constants.py` | **Enige** plaats waar ingrediëntnamen opgesomd staan (`CHOCOLADE_TYPES`, `TOPPING_TYPES`, `ALLE_INGREDIENT_TYPES`). |
| `Item.py` | Basisklasse voor alles wat in de stock zit. Kent `id`, `vervaldatum`, `prijs`, `soort`. |
| `Chocoladeshot.py`, `Honing.py`, `Marshmallow.py`, `Chilipeper.py` | Erven van `Item`, vullen enkel prijs + `soort` in. |
| `Stocks.py` (klasse `Stock`) | Eén tabel per ingrediëntnaam uit `constants.py`; voegt toe/haalt weg via `item.soort`, geen `isinstance`-ketens. |
| `Gebruiker.py`, `Werknemer.py`, `Bestelling.py`, `Prestatie.py`, `Chocolademelk.py` | Domeinobjecten. |
| `adt.py` | Kiest welke datastructuur-implementatie (uit `prototypes/<student>/...`) gebruikt wordt voor tabellen/stack/queue. Wissel hier van implementatie (bv. AVL-boom), de rest van de code werkt via het tabel/stack/queue-contract en moet niet aangepast worden. |

De rode draad in dit ontwerp: **elke opsomming (ingrediëntnamen, welke
werknemers er zijn, ...) staat maar op één plaats gedefinieerd**, en de rest
van de code leest die opsomming uit in plaats van ze te herhalen. Dat is
wat je hieronder in de twee voorbeelden terugziet.

## 2. Stappenplan: nieuw item toevoegen aan de winkel

Voorbeeld: een nieuwe topping "kaneel" (kaneel, €0.40).

1. **`constants.py`** — naam toevoegen aan `TOPPING_TYPES`:
   ```python
   TOPPING_TYPES = ["honing", "marshmallow", "chilipeper", "kaneel"]
   ```
2. **`Kaneel.py`** — nieuwe klasse, naar het patroon van `Honing.py`:
   ```python
   from quetzal.Item import Item

   class Kaneel(Item):
       def __init__(self, id, vervaldatum):
           super().__init__(id, vervaldatum, 0.40, "kaneel")
   ```
3. **`app.py`** — importeren en toevoegen aan `TOPPING_KLASSEN` (bovenaan het bestand):
   ```python
   from quetzal.Kaneel import Kaneel

   TOPPING_KLASSEN = {
       "honing": Honing,
       "marshmallow": Marshmallow,
       "chilipeper": Chilipeper,
       "kaneel": Kaneel,
   }
   ```

Dat is alles. Wat je **niet** moet aanpassen, en waarom:
- `Stocks.py` niet: `Stock.__init__` bouwt zijn tabellen door over `TOPPING_TYPES` te lopen.
- De instructie-herkenning in `_verwerk_initialisatie` niet: die checkt al `elif command in TOPPING_TYPES`.
- De log (header + rijen) niet: die loopt over `ALLE_INGREDIENT_TYPES` (`= CHOCOLADE_TYPES + TOPPING_TYPES`), zowel voor de `colspan`, de kolomkoppen als de cel-waarden — dus "kaneel" verschijnt automatisch als 8ste stock-kolom.

Zelfde redenering voor een nieuwe *chocoladeshot*-kleur (bv. "goud"): daar is
geen aparte klasse per kleur nodig (`Chocoladeshot` neemt de kleur als
parameter), dus dan volstaat stap 1 (`CHOCOLADE_TYPES` in `constants.py`).

## 3. Volledig voorbeeld: "Saldo" (voorbeeldopdracht)

Dit werkt de voorbeeldopdracht "Saldo" uit (gebruikers hebben een
tegoed, bestellen verlaagt het, een nieuwe scriptinstructie verhoogt het,
en de log krijgt een kolom per gebruiker). De opdracht geeft hier 3
deelpunten voor — hieronder telkens welk stuk code bij welk deelpunt hoort.

> Let op: dit is een oefening. Onderstaande wijzigingen staan **niet**
> toegepast in de echte `app.py`/`Gebruiker.py` — de huidige `scenarios/*.txt`
> volgen dit invoerformaat niet, dus zouden erop stuklopen. Dit is bedoeld
> als stappenplan om te volgen wanneer je zo'n vraag effectief op het examen
> krijgt.

### Deelpunt 1 — correct omgaan met saldo's

**1a. Invoerformaat uitbreiden.** `"gebruiker VOORNAAM ACHTERNAAM EMAIL SALDO"`,
met 0 als default. `Gebruiker.py` krijgt een `saldo`-attribuut:

```python
class Gebruiker:
    def __init__(self, id, voornaam, achternaam, email, saldo=0.0):
        ...
        self.saldo = saldo
```

En in `app.py`, `_verwerk_initialisatie`, de `"gebruiker"`-tak:

```python
elif command == "gebruiker":
    self._gebruiker_id += 1
    saldo = float(parts[4]) if len(parts) > 4 else 0.0
    gebruiker = Gebruiker(self._gebruiker_id, parts[1], parts[2], parts[3], saldo)
    gebruiker.key = parts[3]  # email
    self.gebruiker_tabel.tableInsert(gebruiker)
```

**1b. Bestellen verlaagt het saldo; schulden blokkeren nieuwe bestellingen.**
In `_verwerk_bestel_instructie` staat al precies dit patroon voor stock
("niet beschikbaar? → `return`, instructie genegeerd") — dezelfde aanpak
voor saldo, vóór de bestaande voorraadcheck:

```python
def _verwerk_bestel_instructie(self, args, new_orders_workloads):
    email = args[0]
    ingr_names = args[1:-5]
    user_res = self.gebruiker_tabel.tableRetrieve(email)
    if not user_res[1]:
        return
    gebruiker = user_res[0]

    if gebruiker.saldo < 0:          # schulden: net als te weinig stock, gewoon negeren
        return

    voorraad_oke = all(self.stock.heeft_voorraad(name) for name in ingr_names)
    if not voorraad_oke:
        return

    self._bestelling_id += 1
    choco = Chocolademelk(self._bestelling_id)
    for name in ingr_names:
        choco.voeg_toe(self.stock.neem_eerste(name))

    gebruiker.saldo -= choco.bereken_prijs()   # bereken_prijs() bestaat al in Chocolademelk.py!

    ...  # rest ongewijzigd
```

`Chocolademelk.bereken_prijs()` is nu al aanwezig maar wordt nergens
aangeroepen — precies zo'n "ongebruikte methode" is vaak een hint dat de
opdracht die kant op wil.

### Deelpunt 2 — extra scriptinstructie `T saldo GEBRUIKER_EMAIL SALDO`

`_verwerk_script` verzamelt nu al élke instructie na `start` als een
generiek `(commando, args)`-paar, ongeacht welk commando het is — daar moet
dus niets aan veranderen. Enkel de dispatch in `_simuleer` en een nieuwe
handler-methode:

```python
def _simuleer(self, duur, script_instructies):
    ...
    for command, args in script_instructies.get(t, []):
        if command == "bestel":
            self._verwerk_bestel_instructie(args, new_orders_workloads)
        elif command == "stock":
            self._verwerk_stock_instructie(args)
        elif command == "saldo":
            self._verwerk_saldo_instructie(args)
    ...

def _verwerk_saldo_instructie(self, args):
    """Verwerkt een 'saldo'-instructie: verhoogt het saldo van een gebruiker."""
    email, bedrag = args[0], float(args[1])
    user_res = self.gebruiker_tabel.tableRetrieve(email)
    if user_res[1]:
        user_res[0].saldo += bedrag
```

### Deelpunt 3 — extra kolommen in de log

Dit is letterlijk het bestaande werknemer-kolommen-patroon (`worker_log` in
`_generate_log_row`, de werknemer-koppen in `_bouw_html`), maar dan voor
`gebruiker_tabel`:

```python
# in _generate_log_row, na de stock-kolommen:
def gebruiker_log(gebruiker):
    nonlocal row
    row += f"<td>{gebruiker.saldo:.2f}</td>"     # euro, 2 cijfers na de komma — zie tip in de opdracht
self.gebruiker_tabel.traverseTable(gebruiker_log)
```

```python
# in _bouw_html, als nieuwe kolomgroep naast Werknemers/Bestellingen/Stock:
gebruiker_count = self.gebruiker_tabel.tableLength()
html += (
    f'<tr><th rowspan="2">Tijdstip</th>'
    f'<th colspan="{worker_count + 1}">Werknemers</th>'
    f'<th colspan="2">Bestellingen</th>'
    f'<th colspan="{len(ALLE_INGREDIENT_TYPES)}">Stock</th>'
    f'<th colspan="{gebruiker_count}">Gebruikers</th></tr>\n'
)
...
gebruiker_names = []
self.gebruiker_tabel.traverseTable(lambda g: gebruiker_names.append(f"{g.voornaam} {g.achternaam}"))
for name in gebruiker_names:
    html += f"<th>{name}</th>"
```

**Waarom dit vanzelf in de juiste volgorde staat:** `gebruiker_tabel` is een
zoekboom met `key = email` (zie `gebruiker.key = parts[3]`). `traverseTable`
loopt in-order, dus op een BST betekent dat automatisch: gesorteerd op
zoeksleutel. De opdracht-eis "de gebruikers staan in volgorde van hun
zoeksleutel" is dus **gratis** vervuld zodra je `traverseTable` gebruikt in
plaats van bijvoorbeeld een losse Python-lijst bij te houden — geen aparte
sort nodig.

## 4. Checklist voor een willekeurige nieuwe examenvraag

Herbruikbaar stappenplan, gebaseerd op de twee voorbeelden hierboven:

1. **Verandert het invoerformaat?** Voor `start`: pas `_verwerk_initialisatie`
   aan. Na `start`: `_verwerk_script` moet meestal niet aangepast worden (die
   is generiek), enkel de dispatch in `_simuleer` + een nieuwe
   `_verwerk_..._instructie`-methode.
2. **Nieuw attribuut op een bestaande entiteit?** Pas de domeinklasse aan
   (`Gebruiker.py`, `Werknemer.py`, ...) — meestal een extra constructor-parameter
   met een default-waarde.
3. **Nieuwe bedrijfsregel** (bv. "geen bestelling bij schuld")? Zoek het
   bestaande "instructie wordt genegeerd bij..."-patroon op (stock-check in
   `_verwerk_bestel_instructie`) en voeg je eigen `if ...: return` er vóór toe.
4. **Extra kolom(men) in de log?** Kopieer het werknemer-kolompatroon:
   `tabel.traverseTable(...)` in `_generate_log_row` voor de celwaarden, en in
   `_bouw_html` een `colspan` + kopnamen via diezelfde `traverseTable`.
5. **Nieuw ingrediënt/item-type?** Zie sectie 2 hierboven — `constants.py`
   (+ `TOPPING_KLASSEN` in `app.py` als het een topping is), de rest volgt
   vanzelf mee.
