import importlib
import importlib.util
import importlib.machinery
import sys
from types import ModuleType

PY_SOURCE = 1
PY_COMPILED = 2
C_EXTENSION = 3
PY_RESOURCE = 4
PKG_DIRECTORY = 5
C_BUILTIN = 6
PY_FROZEN = 7

def load_source(modname, filename):
    loader = importlib.machinery.SourceFileLoader(modname, filename)
    spec = importlib.util.spec_from_file_location(modname, filename, loader=loader)
    if spec is None:
        raise ImportError(f"Cannot find spec for {modname} at {filename}")
    module = importlib.util.module_from_spec(spec)
    # It's important to add the module to sys.modules BEFORE exec_module
    sys.modules[modname] = module
    spec.loader.exec_module(module)
    return module

def find_module(name, path=None):
    try:
        spec = importlib.util.find_spec(name, path)
        if spec is None:
            raise ImportError(f"No module named '{name}'", name=name)
        # Reconstruct the old (file, pathname, description) tuple as best we can.
        # For most use cases that relied on this, returning (None, origin, ...) is sufficient.
        if spec.origin:
            return (None, spec.origin, ("", "", PY_SOURCE))
        else:
            return (None, name, ("", "", C_BUILTIN if name in sys.builtin_module_names else PY_FROZEN))
    except (ImportError, ValueError, ModuleNotFoundError):
        raise ImportError(f"No module named '{name}'", name=name)


def load_module(name, file=None, filename=None, details=None):
    if name in sys.modules:
        return sys.modules[name]
    try:
        module = importlib.import_module(name)
        return module
    except ImportError as e:
        # The original shim could hide real import errors. It's better to re-raise.
        raise e

def new_module(name):
    return ModuleType(name)

def get_suffixes():
    return importlib.machinery.all_suffixes()

def is_builtin(name):
    return name in sys.builtin_module_names

def is_frozen(name):
    try:
        spec = importlib.util.find_spec(name)
        return spec is not None and spec.origin == 'frozen'
    except (ImportError, ValueError, ModuleNotFoundError):
        return False

def reload(module):
    return importlib.reload(module)

# These are no-ops in modern Python's import system
def acquire_lock():
    pass

def release_lock():
    pass

def lock_held():
    return False
