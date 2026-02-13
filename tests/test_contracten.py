import importlib
import pathlib
from tests.utils import add_message, check_contract, iterate_modules


FILES = {
    "bst.py": ("BST", "bst"),
    "my_queue.py": ("MyQueue", "queue"),
    "my_stack.py": ("MyStack", "stack"),
    "hashmap.py": ("Hashmap", "hashmap"),
    "heap.py": ("Heap", "heap"),
    "red_black_tree.py": ("RedBlackTree", "tree"),
    "two_three_four_tree.py": ("TwoThreeFourTree", "tree"),
    "two_three_tree.py": ("TwoThreeTree", "tree"),
}
REQUIRED_FILES = {"bst.py", "my_stack.py", "my_queue.py"}
ADVANCED_FILES = {"hashmap.py", "heap.py", "red_black_tree.py", "two_three_four_tree.py", "two_three_tree.py"}


@add_message("De implementaties in de gas map zijn nog niet in orde.")
def test_gas_map():
    for student_dir in iterate_modules(pathlib.Path("../gas")):
        student_identifier = student_dir.name
        student_files = {f.name for f in student_dir.glob("*.py")}

        # check required and excess files
        missing_files = REQUIRED_FILES - student_files
        excess_files = student_files - (REQUIRED_FILES | ADVANCED_FILES)
        advanced_files = student_files & ADVANCED_FILES
        if len(missing_files) > 0:
            raise AssertionError(f"In gas/{student_identifier} ontbreken de volgende verplichte bestanden: {missing_files}.")
        if len(advanced_files) == 0:
            raise AssertionError(f"In gas/{student_identifier} ontbreekt een geavanceerde datastructuur.")
        if len(excess_files) > 0:
            raise AssertionError(f"In gas/{student_identifier} zitten onbekende bestanden: {excess_files}.")

        # check contracts
        for file in student_files:
            # import module
            module_name = file[:-3]
            module = importlib.import_module(f"gas.{student_identifier}.{module_name}")

            # check contract
            cls_name, contact_name = FILES[file]
            check_contract(getattr(module, cls_name), contact_name)
