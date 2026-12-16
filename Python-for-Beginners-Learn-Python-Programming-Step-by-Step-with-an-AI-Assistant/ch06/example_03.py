# secret_loader.py — Reading API keys safely from environment variables
import os

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("No OPENAI_API_KEY set; running in offline stub mode.")
else:
    masked = api_key[:4] + "..." + api_key[-4:]
    print("Loaded key:", masked)
