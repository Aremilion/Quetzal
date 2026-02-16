import functools
import hashlib
import pathlib
import re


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


def hash_output(output: str):
    return hashlib.sha256(re.sub(r"\s+", "", output).encode("utf-8")).hexdigest()
