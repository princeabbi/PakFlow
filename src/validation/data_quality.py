
import pandas as pd


def validate_transport_data(df):
    required_columns = [
        "event_id",
        "vehicle_type",
        "location",
        "passenger_count",
        "speed_kmh",
        "event_timestamp",
        "fare_pkr",
        "batch_date",
    ]

    errors = []

    # Check missing columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing columns: {missing_columns}"
        )
        return errors

    # Check duplicate event IDs
    if df["event_id"].duplicated().any():
        errors.append("Duplicate event IDs found")

    # Check missing values
    if df[required_columns].isnull().any().any():
        errors.append("Missing values found")

    # Check invalid numeric values
    if (df["passenger_count"] < 0).any():
        errors.append("Negative passenger count found")

    if not df["speed_kmh"].between(0, 200).all():
        errors.append("Invalid speed values found")

    if (df["fare_pkr"] < 0).any():
        errors.append("Negative fare values found")

    return errors
