# check_env.py — Verify Python version, OS, and executable path
import sys
import platform

print("Python Version:", sys.version.split()[0])
print("Operating System:", platform.system(), platform.release())
print("Executable Path:", sys.executable)
