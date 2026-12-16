from importlib import resources
import json


def load_packaged_defaults(package_name: str = "pricewatch") -> dict:
    """Load a JSON resource bundled inside an installed Python package."""
    resource = resources.files(package_name).joinpath("data/defaults.json")
    return json.loads(resource.read_text(encoding="utf-8"))


if __name__ == "__main__":
    # Demonstrating importlib.resources on Python's built-in json package
    pkg_files = resources.files("json")
    has_init = pkg_files.joinpath("__init__.py").is_file()
    print("json/__init__.py found via importlib.resources:", has_init)
