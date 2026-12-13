
import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[2]
SILVER_DIR = BASE_DIR / "data" / "silver"
GOLD_DIR = BASE_DIR / "data" / "gold"


def transform_to_gold():
    GOLD_DIR.mkdir(parents=True, exist_ok=True)

    input_files = sorted(
        SILVER_DIR.glob("batch_date=*/transport.parquet")
    )

    if not input_files:
        logging.warning("No Silver data found.")
        return

    all_data = []

    for input_file in input_files:
        df = pd.read_parquet(input_file)

        if not df.empty:
            all_data.append(df)

    if not all_data:
        logging.warning("Silver data is empty.")
        return

    data = pd.concat(all_data, ignore_index=True)

    # 1. Daily Summary
    daily_summary = (
        data.groupby("batch_date")
        .agg(
            total_records=("event_id", "count"),
            total_passengers=("passenger_count", "sum"),
            average_speed_kmh=("speed_kmh", "mean"),
            total_fare_pkr=("fare_pkr", "sum"),
        )
        .reset_index()
        .sort_values("batch_date")
    )

    daily_summary.to_parquet(
        GOLD_DIR / "transport_daily_summary.parquet",
        index=False,
    )

    logging.info("Gold daily summary created.")

    # 2. Vehicle-wise Summary
    if "vehicle_type" in data.columns:
        vehicle_summary = (
            data.groupby("vehicle_type")
            .agg(
                total_records=("event_id", "count"),
                total_passengers=("passenger_count", "sum"),
                average_speed_kmh=("speed_kmh", "mean"),
                total_fare_pkr=("fare_pkr", "sum"),
            )
            .reset_index()
            .sort_values("total_records", ascending=False)
        )

        vehicle_summary.to_parquet(
            GOLD_DIR / "transport_vehicle_summary.parquet",
            index=False,
        )

        logging.info("Gold vehicle summary created.")

    # 3. Location-wise Summary
    if "location" in data.columns:
        location_summary = (
            data.groupby("location")
            .agg(
                total_records=("event_id", "count"),
                total_passengers=("passenger_count", "sum"),
                average_speed_kmh=("speed_kmh", "mean"),
                total_fare_pkr=("fare_pkr", "sum"),
            )
            .reset_index()
            .sort_values("total_records", ascending=False)
        )

        location_summary.to_parquet(
            GOLD_DIR / "transport_location_summary.parquet",
            index=False,
        )

        logging.info("Gold location summary created.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    transform_to_gold()
