rm -f dev.db && python scripts/seed.py
python -m unittest discover -s tests
npx tsc --noEmit
curl -s -X POST http://127.0.0.1:8000/api/tasks -H "Content-Type: application/json" -d '{"title":"Demo","cents":-1}'
