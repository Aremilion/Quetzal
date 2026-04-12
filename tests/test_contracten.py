import importlib
import pathlib
from tests.utils import add_message, iterate_modules


FILES = {
    "bst.py": [("BST", "bst"), ("BSTTable", "table")],
    "my_queue.py": [("MyQueue", "queue")],
    "my_stack.py": [("MyStack", "stack")],
    "hashmap.py": [("Hashmap", "table")],
    "heap.py": [("Heap", "heap"), ("HeapQueue", "queue")],
    "red_black_tree.py": [("RedBlackTree", "tree"), ("RedBlackTreeTable", "table")],
    "two_three_four_tree.py": [("TwoThreeFourTree", "tree"), ("TwoThreeFourTreeTable", "table")],
    "two_three_tree.py": [("TwoThreeTree", "tree"), ("TwoThreeTreeTable", "table")],
}
REQUIRED_FILES = {"bst.py", "my_queue.py", "my_stack.py"}
ADVANCED_FILES = {"hashmap.py", "heap.py", "red_black_tree.py", "two_three_four_tree.py", "two_three_tree.py"}
CONTRACTEN = {
    "bst": ({"isEmpty", "searchTreeInsert", "searchTreeDelete", "searchTreeRetrieve", "inorderTraverse"}, {}),
    "heap": ({"heapIsEmpty", "heapInsert", "heapDelete"}, {"inorderTraverse"}),
    "queue": ({"isEmpty", "enqueue", "dequeue", "getFront"}, {}),
    "stack": ({"isEmpty", "push", "pop", "getTop"}, {}),
    "tree": ({"isEmpty", "insertItem", "deleteItem", "retrieveItem", "inorderTraverse"}, {}),
    "table": ({"tableIsEmpty", "tableLength", "tableInsert", "tableDelete", "tableRetrieve", "traverseTable"}, {}),
}


def check_contract(cls, contract):
    required_methods, extra_methods = CONTRACTEN[contract]
    allowed_methods =  {*required_methods, *extra_methods}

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


@add_message("De implementaties in de prototypes map zijn nog niet in orde (zie Sectie 12 van de opdracht voor meer informatie).")
def test_gas_map():
    prototypes_path = pathlib.Path(__file__).parent.parent / "prototypes"
    for student_dir in iterate_modules(prototypes_path):
        student_identifier = student_dir.name
        if student_identifier in ["versie2", "indienenGIT1", "feedback.md"]:
            continue

        student_files = {f.name for f in student_dir.glob("*.py")}

        # check required and excess files
        missing_files = REQUIRED_FILES - student_files
        excess_files = student_files - (REQUIRED_FILES | ADVANCED_FILES)
        advanced_files = student_files & ADVANCED_FILES
        if len(missing_files) > 0:
            continue # Skip if this is not a full student ADT folder

        if len(advanced_files) == 0:
            raise AssertionError(f"In prototypes/{student_identifier} ontbreekt een geavanceerde datastructuur.")

        # check contracts
        for file in student_files:
            if file not in FILES: continue
            # import module
            module_name = file[:-3]
            module = importlib.import_module(f"prototypes.{student_identifier}.{module_name}")

            # check contract
            for cls_name, contact_name in FILES[file]:
                if hasattr(module, cls_name):
                    check_contract(getattr(module, cls_name), contact_name)