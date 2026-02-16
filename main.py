"""
!DE CODE IN DIT BESTAND MOET NIET (MAAR MAG WEL) AANGEPAST WORDEN!

Dit is een helper bestand om tijdens het ontwikkelen snel jullie systeem te testen.
Deze code roept het systeem aan met een bepaald invoerbestand.
Je kan zo gemakkelijk zelf invoerbestanden maken om zaken te testen.

Het commando `python main.py voorbeeld` zal het invoerbestand `scenarios/voorbeeld.txt` lezen
en een log schrijven naar `scenarios/voorbeeld.html`.

Zie quetzal/app.py voor meer informatie over de App klasse die jullie moeten implementeren.
"""

import argparse
import pathlib
import sys

from quetzal.app import App


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("scenario_name", type=str)
    args = parser.parse_args()

    scenario_main_path = (
        pathlib.Path("scenarios") / args.scenario_name
    ).with_suffix(".txt")
    scenario_output_path = (
        pathlib.Path("scenarios") / args.scenario_name
    ).with_suffix(".html")

    if not scenario_main_path.is_file():
        print(f"Scenario `{scenario_main_path}` bestaat niet", file=sys.stderr)
        exit(1)

    app_instance = App()
    with open(scenario_main_path) as scenario_main_file:
        scenario = scenario_main_file.read()
        output = app_instance.run(scenario)

        with open(scenario_output_path, "w") as scenario_output_file:
            scenario_output_file.write(output)
            print(f"Output geschreven naar `{scenario_output_path}`")
