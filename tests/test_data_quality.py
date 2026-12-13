
import pandas as pd

from src.validation.data_quality import validate_transport_data


def sample_data():
    return pd.DataFrame({
        "event_id": ["PF-001", "PF-002"],
        "vehicle_type": ["Bus", "Car"],
        "location": ["Hayatabad", "Saddar"],
        "passenger_count": [10, 5],
        "speed_kmh": [50, 60],
        "event_timestamp": [
            "2026-12-01T10:00:00",
            "2026-12-01T11:00:00",
        ],
        "fare_pkr": [200, 600],
        "batch_date": ["2026-12-01", "2026-12-01"],
    })


def test_valid_data_has_no_errors():
    df = sample_data()

    errors = validate_transport_data(df)

    assert errors == []


def test_duplicate_event_ids_are_detected():
    df = sample_data()
    df.loc[1, "event_id"] = "PF-001"

    errors = validate_transport_data(df)

    assert "Duplicate event IDs found" in errors


def test_negative_passenger_count_is_detected():
    df = sample_data()
    df.loc[0, "passenger_count"] = -5

    errors = validate_transport_data(df)

    assert "Negative passenger count found" in errors


def test_invalid_speed_is_detected():
    df = sample_data()
    df.loc[0, "speed_kmh"] = 250

    errors = validate_transport_data(df)

    assert "Invalid speed values found" in errors


def test_negative_fare_is_detected():
    df = sample_data()
    df.loc[0, "fare_pkr"] = -100

    errors = validate_transport_data(df)

    assert "Negative fare values found" in errors

def test_missing_values_are_detected():
    df = sample_data()
    df.loc[0, "location"] = None

    errors = validate_transport_data(df)

    assert "Missing values found" in errors


def test_missing_columns_are_detected():
    df = sample_data()
    df = df.drop(columns=["location"])

    errors = validate_transport_data(df)

    assert "Missing columns: ['location']" in errors
