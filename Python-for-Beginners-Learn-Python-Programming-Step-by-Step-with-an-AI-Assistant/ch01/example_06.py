# verify_venv.py — Confirm whether a virtual environment is active
import sys

in_venv = sys.prefix != sys.base_prefix
print("Virtual environment active:", in_venv)
print("Active prefix:", sys.prefix)
