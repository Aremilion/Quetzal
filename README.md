# Quetzal

Simulation of a hot chocolate bar, made by Imran, Jules Vanhees, Warre Beeckmans and Daniel in our first year of computer science at the University of Antwerp, for the course *Gegevensabstractie en -structuren* (2025-2026).

The program reads a script with stock (chocolate shots, toppings), users, employees and orders, then simulates the bar step by step: employees pick up orders, use up stock and finish drinks. The result is an HTML table with one row per time step.

The point of the course was the data structures. Every table, stack and queue in the simulation goes through our own implementations (binary search tree, 2-3-4 tree, stack, queue), and `quetzal/adt.py` picks which one is used.

## Layout

| Path | Contents |
|---|---|
| `quetzal/` | The simulation (final version) |
| `prototypes/<name>/` | Each student's own data structures and first prototype |
| `gas/<name>/` | Earlier data structure exercises per student |
| `scenarios/`, `tests/scenarios/` | Input scripts, with the expected HTML output from the course (`*.model.html`) |
| `tests/` | pytest tests for contracts, functionality and the scenarios |

## Run

```sh
pip install -r requirements.txt
python main.py              # list scenarios
python main.py scenario1    # run one, writes the HTML log next to the scenario
python main.py all
pytest
```
