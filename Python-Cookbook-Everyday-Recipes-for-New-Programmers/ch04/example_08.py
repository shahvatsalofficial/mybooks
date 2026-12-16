import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import sys


def setup_file_logger(log_path: Path) -> logging.Logger:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("app_rotator")
    logger.setLevel(logging.INFO)

    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.INFO)

    file_handler = RotatingFileHandler(
        log_path, maxBytes=100_000, backupCount=2, encoding="utf-8"
    )
    file_handler.setLevel(logging.WARNING)

    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    console.setFormatter(fmt)
    file_handler.setFormatter(fmt)

    logger.addHandler(console)
    logger.addHandler(file_handler)
    return logger
