"""Reads test data from the test_data folder."""
import json
from pathlib import Path

DATA_FOLDER = Path(__file__).resolve().parents[1] / "test_data"


def read_json(file_name):
    path = DATA_FOLDER / file_name
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise FileNotFoundError(f"Test data file is missing: {path}")
    except json.JSONDecodeError as error:
        raise ValueError(f"Test data file is not valid JSON: {path} ({error})")
