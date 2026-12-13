
import logging
from pathlib import Path

import pandas as pd

from src.validation.data_quality import validate_transport_data


BASE_DIR = Path(__file__).resolve().parents[2]
BRONZE_DIR = BASE_DIR / "data" / "bronze"
SILVER_DIR = BASE_DIR / "data" / "silver"


def clean_transport_data(df):
    df = df.copy()

    # Remove duplicate records
    df = df.drop_duplicates(subset=["event_id"])

    # Convert columns to correct data types
    df["passenger_count"] = pd.to_numeric(
        df["passenger_count"], errors="coerce"
    )

    df["speed_kmh"] = pd.to_numeric(
        df["speed_kmh"], errors="coerce"
    )

    df["fare_pkr"] = pd.to_numeric(
        df["fare_pkr"], errors="coerce"
    )

    df["event_timestamp"] = pd.to_datetime(
        df["event_timestamp"], errors="coerce"
    )

    # Remove missing values
    df = df.dropna(
        subset=[
            "event_id",
            "vehicle_type",
            "location",
            "passenger_count",
            "speed_kmh",
            "event_timestamp",
            "fare_pkr",
            "batch_date",
        ]
    )

    # Remove invalid records
    df = df[
        (df["passenger_count"] >= 0)
        & (df["speed_kmh"].between(0, 200))
        & (df["fare_pkr"] >= 0)
    ].copy()

    # Convert columns to integer
    df["passenger_count"] = df["passenger_count"].astype("int64")
    df["fare_pkr"] = df["fare_pkr"].astype("int64")

    return df


def transform_to_silver():

    SILVER_DIR.mkdir(parents=True, exist_ok=True)

    input_files = sorted(
        BRONZE_DIR.glob("transport_*.csv")
    )

    for input_file in input_files:

        logging.info("Cleaning %s", input_file.name)

        df = pd.read_csv(input_file)

        # Data Quality Validation
        errors = validate_transport_data(df)

        if errors:
            logging.warning(
                "Data quality issues in %s:",
                input_file.name
            )

            for error in errors:
                logging.warning("- %s", error)

        else:
            logging.info(
                "Data quality checks passed for %s",
                input_file.name
            )

        # Clean the data
        cleaned = clean_transport_data(df)

        if cleaned.empty:
            logging.warning(
                "No valid records in %s",
                input_file.name
            )
            continue

        # Create batch partition
        batch_date = str(cleaned["batch_date"].iloc[0])

        output_dir = SILVER_DIR / f"batch_date={batch_date}"
        output_dir.mkdir(parents=True, exist_ok=True)

        # Save cleaned data as Parquet
        cleaned.to_parquet(
            output_dir / "transport.parquet",
            index=False
        )

        logging.info(
            "Saved Silver data for %s",
            batch_date
        )
