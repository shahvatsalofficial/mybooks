# logging_demo.py — Clean structured warnings with the logging module
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logging.info("Loaded pybuddy configuration.")
logging.warning("Offline mode active; skipping live API sync.")
