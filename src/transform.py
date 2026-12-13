import logging
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
GOLD_DIR = BASE_DIR / "data" / "gold"
GOLD_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def clean_transport_data(df):
    df = df.copy()
    df = df.drop_duplicates(subset=["event_id"])

    df["passenger_count"] = pd.to_numeric(df["passenger_count"], errors="coerce")
    df["speed_kmh"] = pd.to_numeric(df["speed_kmh"], errors="coerce")
    df["fare_pkr"] = pd.to_numeric(df["fare_pkr"], errors="coerce")
    df["event_timestamp"] = pd.to_datetime(df["event_timestamp"], errors="coerce")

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
    df = df[
        (df["passenger_count"] >= 0)
        & (df["speed_kmh"].between(0, 200))
        & (df["fare_pkr"] >= 0)
    ].copy()
    df["passenger_count"] = df["passenger_count"].astype("int64")
    df["fare_pkr"] = df["fare_pkr"].astype("int64")
    df["batch_date"] = df["batch_date"].astype(str)

    return df


def transform_all_batches():
    GOLD_DIR.mkdir(parents=True, exist_ok=True)
    summary_rows = []
    input_files = sorted(RAW_DIR.glob("transport_*.csv"))

    for input_path in input_files:
        logging.info("Transforming %s", input_path.name)
        cleaned = clean_transport_data(pd.read_csv(input_path))
        if cleaned.empty:
            logging.warning("No valid records in %s", input_path.name)
            continue

        batch_date = str(cleaned["batch_date"].iloc[0])
        output_dir = GOLD_DIR / f"batch_date={batch_date}"
        output_dir.mkdir(parents=True, exist_ok=True)
        cleaned.to_parquet(output_dir / "transport.parquet", index=False)
        summary_rows.append(
            {
                "batch_date": batch_date,
                "total_records": len(cleaned),
                "total_passengers": int(cleaned["passenger_count"].sum()),
                "average_speed_kmh": float(cleaned["speed_kmh"].mean()),
                "total_fare_pkr": int(cleaned["fare_pkr"].sum()),
            }
        )

    if summary_rows:
        summary = pd.DataFrame(summary_rows).sort_values("batch_date")
        summary.to_parquet(GOLD_DIR / "transport_daily_summary.parquet", index=False)
        logging.info("Wrote daily summary for %d batches", len(summary))

    return summary_rows
