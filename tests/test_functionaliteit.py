from pathlib import Path

import pytest
from tests.utils import add_message, hash_output


SCENARIOS = {
    "init": "e58de5edff5d3fbca57e8501308930d2a683baadbc8833f24c52960b8238089e",
    "scenario1": "f19b31eaf66325c1db65c8d76bf032079d4d3ee2c750ee5acba8cda1f352833d",
    "scenario2": "85c39da9d3dcff872f787e52d86b27bd1a9992ce129cfd03ebca7589024232fb",
    "extra1": "625ae0f48b86a5713fc717eb5c8f59e5ed4cbff73c5f3cf2f03d905ca40abfbd",
    "extra2": "6001d16d43232d65bbc4b83f14649b0b0854218a5b78d46d623a1d3fa149fd74",
    "extra3": "8260920545361f834a1042b4836a5bf7c64adc6d3a8be0077c07efdc065c05e0",
    "extra4": "668bfcce601e141dcb9ce03900c146e76291eb8178edd7c6c6393cd89580a3b8",
}


@pytest.mark.parametrize("scenario_name", SCENARIOS.keys())
@add_message("Scenario werd niet juist verwerkt.")
def test_scenario(scenario_name: str):
    from quetzal.app import App

    app_instance = App()

    expected_hash = SCENARIOS[scenario_name]

    scenarios_dir = Path(__file__).parent.parent / "scenarios"
    scenario_main_path = (scenarios_dir / scenario_name).with_suffix(".txt")
    scenario_output_path = (scenarios_dir / scenario_name).with_suffix(".html")

    with open(scenario_main_path) as scenario_main_file:
        scenario = scenario_main_file.read()
        output = app_instance.run(scenario)

        with open(scenario_output_path, "w") as scenario_output_file:
            scenario_output_file.write(output)

        try:
            assert hash_output(output) == expected_hash, "De log output is fout"
        except:
            raise RuntimeError(f"Er zit een fout in de log `tests/{scenario_output_path}` voor invoerbestand `tests/{scenario_main_path}`.")


@add_message("De honing stock bestaat niet uit aparte honing objecten in een tabel.")
def test_honing_stock():
    from quetzal.app import App

    scenarios_dir = Path(__file__).parent.parent / "scenarios"
    scenario_main_path = (scenarios_dir / "scenario1").with_suffix(".txt")

    app_instance = App()
    honing_stock_tabel = app_instance.get_honing_stock_tabel()

    assert honing_stock_tabel.tableIsEmpty()

    with open(scenario_main_path) as scenario_main_file:
        app_instance.run(scenario_main_file.read())

    assert app_instance.get_honing_stock_tabel() is honing_stock_tabel
    assert honing_stock_tabel.tableLength() == 9
