from tests.utils import add_message


@add_message("De klasse quetzal/app.py::App bestaat niet of werkt niet correct.")
def test_app():
    # test of App geïmporteerd en geïnstantieerd kan worden
    try:
        from quetzal.app import App
        app_instance = App()
    except:
        raise RuntimeError("App kon niet gevonden of aangemaakt worden.")

    # test of interne datastructuren opgevraagd kunnen worden voor het uitvoeren van een script
    try:
        werknemer_tabel = app_instance.get_werknemer_tabel()
        werknemer_stack = app_instance.get_werknemer_stack()
        bestelling_queue = app_instance.get_bestelling_queue()
        honing_stock_tabel = app_instance.get_honing_stock_tabel()
        assert werknemer_tabel is not None
        assert werknemer_stack is not None
        assert bestelling_queue is not None
        assert honing_stock_tabel is not None
    except:
        raise RuntimeError("Interne datastructuren moeten opgevraagd kunnen worden voor een script wordt uitgevoerd.")

    # test of een leeg scenario uitgevoerd kan worden en een string teruggeeft
    try:
        result = app_instance.run("")
        assert isinstance(result, str), "Resultaat van leeg script uitvoeren moet een string zijn."
    except:
        raise RuntimeError("Leeg script kon niet uitgevoerd worden")

    # test of de interne datastructuren nog steeds dezelfde objecten zijn na het uitvoeren van een script
    try:
        assert werknemer_tabel is app_instance.get_werknemer_tabel()
        assert werknemer_stack is app_instance.get_werknemer_stack()
        assert bestelling_queue is app_instance.get_bestelling_queue()
        assert honing_stock_tabel is app_instance.get_honing_stock_tabel()
    except:
        raise RuntimeError("Interne datastructuren moeten zelfde objecten zijn na het uitvoeren van een script.")
