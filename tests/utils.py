import functools
import pathlib


def add_message(message: str):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            try:
                return fn(*args, **kwargs)
            except Exception as e:
                raise RuntimeError(message) from e

        return wrapper

    return decorator


def iterate_modules(path: pathlib.Path):
    for sub_module in path.iterdir():
        if not sub_module.is_dir() or sub_module.name == "__pycache__":
            continue
        yield sub_module


CONTRACTEN = {
    "bst": {"isEmpty", "searchTreeInsert", "searchTreeDelete", "searchTreeRetrieve", "inorderTraverse"},
    "hashmap": {"isEmpty", "tableInsert", "tableRetrieve", "tableDelete"},
    "heap": {"heapIsEmpty", "heapInsert", "heapDelete"},
    "queue": {"isEmpty", "enqueue", "dequeue", "getFront"},
    "stack": {"isEmpty", "push", "pop", "getTop"},
    "tree": {"isEmpty", "insertItem", "deleteItem", "retrieveItem", "inorderTraverse"},
    "table": {"tableIsEmpty", "tableLength", "tableInsert", "tableDelete", "tableRetrieve", "traverseTable"},
}


def check_contract(cls, contract):
    allowed_methods = CONTRACTEN[contract]
    required_methods = CONTRACTEN[contract]

    if contract == "heap":
        allowed_methods = {*allowed_methods, "inorderTraverse"}

    found_methods = set()
    for attr_name in dir(cls):
        attr = getattr(cls, attr_name)

        # skip variables
        if not callable(attr):
            continue

        # skip private methods
        if attr_name.startswith("__") or attr_name.startswith("_"):
            continue

        # skip allowed methods
        if attr_name in allowed_methods:
            found_methods.add(attr_name)
            continue

        raise RuntimeError(f"Onbekende methode `{attr_name}` gevonden in {cls.__module__}.{cls.__name__}.")

    # check missing
    missing_methods = required_methods - found_methods
    if len(missing_methods) > 0:
        raise RuntimeError(f"Methode {missing_methods} ontbreekt in {cls.__module__}.{cls.__name__}.")
