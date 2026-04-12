"""
Helper bestand om scenario's uit te voeren.
Gebruik:
  python main.py scenario1 scenario2    -> Voert specifieke scenario's uit
  python main.py all                    -> Voert ALLE scenario's uit
  python main.py                        -> Toont beschikbare scenario's
"""

import argparse
import pathlib
import sys
import os

from quetzal.app import App

def get_available_scenarios():
    """Zoekt alle .txt bestanden in scenarios/ en tests/scenarios/"""
    paths = [pathlib.Path("scenarios"), pathlib.Path("tests/scenarios")]
    scenarios = set()
    for p in paths:
        if p.exists():
            for f in p.glob("*.txt"):
                scenarios.add(f.stem)
    return sorted(list(scenarios))

def run_scenario(name):
    """Voert een enkel scenario uit en schrijft de output."""
    scenario_main_path = pathlib.Path("scenarios") / f"{name}.txt"
    if not scenario_main_path.is_file():
        scenario_main_path = pathlib.Path("tests/scenarios") / f"{name}.txt"

    if not scenario_main_path.is_file():
        print(f"  [Error] Scenario `{name}` niet gevonden.")
        return False

    # Output gaat naar scenarios/ of root
    out_dir = pathlib.Path("scenarios")
    if not out_dir.exists():
        out_dir = pathlib.Path(".")
    scenario_output_path = out_dir / f"{name}.html"

    try:
        app_instance = App()
        with open(scenario_main_path) as f:
            output = app_instance.run(f.read())
            with open(scenario_output_path, "w") as out_f:
                out_f.write(output)
        print(f"  [OK] {name} -> {scenario_output_path}")
        return True
    except Exception as e:
        print(f"  [FAIL] {name}: {e}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("scenario_names", type=str, nargs='*', help="Namen van scenario's of 'all'")
    args = parser.parse_args()

    available = get_available_scenarios()

    if not args.scenario_names:
        print("Beschikbare scenario's:")
        for s in available:
            print(f"  - {s}")
        print("\nGebruik: python main.py <naam> of python main.py all")
        sys.exit(0)

    targets = []
    if "all" in args.scenario_names:
        targets = available
    else:
        targets = args.scenario_names

    print(f"Systeem wordt uitgevoerd voor {len(targets)} scenario('s)...")
    for target in targets:
        run_scenario(target)
