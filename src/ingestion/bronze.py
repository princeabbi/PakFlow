
import logging
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"
BRONZE_DIR = BASE_DIR / "data" / "bronze"


def ingest_to_bronze():
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    input_files = sorted(RAW_DIR.glob("transport_*.csv"))

    if not input_files:
        logging.warning("No raw CSV files found.")
        return []

    copied_files = []

    for input_file in input_files:
        output_file = BRONZE_DIR / input_file.name

        shutil.copy2(input_file, output_file)

        logging.info("Copied %s to Bronze", input_file.name)
        copied_files.append(output_file)

    return copied_files
