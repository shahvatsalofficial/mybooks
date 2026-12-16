# test_storage_tmp.py — Testing file I/O safely with pytest's tmp_path
from pathlib import Path
import json


def save_json(data: list[dict], target: Path) -> None:
    target.write_text(json.dumps(data), encoding="utf-8")


def test_save_json_creates_file(tmp_path: Path):
    test_file = tmp_path / "sessions.json"
    save_json([{"topic": "Tests", "minutes": 20}], test_file)
    assert test_file.exists()
    assert json.loads(test_file.read_text(encoding="utf-8"))[0]["topic"] == "Tests"
