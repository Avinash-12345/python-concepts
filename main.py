from importlib import import_module
from pathlib import Path
import sys


def list_concept_modules(root_dir: Path) -> list[str]:
    """Find runnable Python files inside numbered concept folders (e.g., 01_basics/variables.py)."""
    modules: list[str] = []
    for folder in sorted(root_dir.iterdir()):
        if folder.is_dir() and not folder.name.startswith((".", "_")):
            for py_file in sorted(folder.glob("*.py")):
                if not py_file.name.startswith("_"):
                    modules.append(f"{folder.name}.{py_file.stem}")
    return modules


def run_module(module_path: str) -> None:
    """Import a module and call its main() function if present."""
    print(f"\n--- Running: {module_path} ---")
    module = import_module(module_path)

    entry = getattr(module, "main", None)
    if callable(entry):
        entry()
    else:
        print(f"No main() function found in '{module_path}'. Add 'def main() -> None:' to run it here.")


def main() -> None:
    project_root = Path(__file__).resolve().parent
    available = list_concept_modules(project_root)

    if not available:
        print("No concept scripts found yet. Add a folder like '01_basics/variables.py' to start.")
        return

    # Optional CLI argument: python3 main.py 02_functions.functions
    if len(sys.argv) > 1:
        target = sys.argv[1]
        if target not in available:
            print(f"Module '{target}' not found. Available modules:")
            for mod in available:
                print(f"  - {mod}")
            return
        run_module(target)
        return

    print("Python Learning Concepts Runner")
    print("Available modules:")
    for mod in available:
        print(f"  - {mod}")

    run_module(available[0])


if __name__ == "__main__":
    main()