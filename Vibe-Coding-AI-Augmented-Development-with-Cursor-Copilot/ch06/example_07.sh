python -m unittest discover -s tests
python -c "import pulseledger.models, pulseledger.validators, pulseledger.services"
python scripts/check_cycles.py
git diff --stat
