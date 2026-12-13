import random
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

LOCATIONS = [
    "University Town",
    "Hayatabad",
    "Saddar",
    "Board Bazaar",
    "Ring Road",
    "Gulbahar",
    "Dabgari",
]
VEHICLES = ["Bus", "Rickshaw", "Car", "Motorbike"]


def generate_transport_data(batch_date, records=1000):
    random.seed(batch_date)
    start_time = datetime.strptime(batch_date, "%Y-%m-%d")
    data = []

    for index in range(records):
        vehicle_type = random.choice(VEHICLES)
        passenger_count = random.randint(1, 50)
        fare_per_passenger = {
            "Bus": 20,
            "Rickshaw": 80,
            "Car": 120,
            "Motorbike": 40,
        }[vehicle_type]
        event_time = start_time + timedelta(seconds=random.randrange(86400))
        data.append(
            {
                "event_id": f"PF-{batch_date}-{index + 1:04d}",
                "vehicle_type": vehicle_type,
                "location": random.choice(LOCATIONS),
                "passenger_count": passenger_count,
                "speed_kmh": round(random.uniform(5, 120), 1),
                "event_timestamp": event_time.isoformat(),
                "fare_pkr": passenger_count * fare_per_passenger,
                "batch_date": batch_date,
            }
        )

    return pd.DataFrame(data)


def generate_all_batches(start_date="2026-12-01", days=3, records=1000):
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    first_day = datetime.strptime(start_date, "%Y-%m-%d").date()
    generated_files = []

    for day_offset in range(days):
        batch_date = (first_day + timedelta(days=day_offset)).isoformat()
        output_path = RAW_DIR / f"transport_{batch_date}.csv"
        generate_transport_data(batch_date, records).to_csv(output_path, index=False)
        generated_files.append(output_path)

    return generated_files
