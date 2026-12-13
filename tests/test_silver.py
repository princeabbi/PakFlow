
import pandas as pd

from src.transformation.silver import clean_transport_data


def create_test_data():
    return pd.DataFrame({
        "event_id": ["PF-1", "PF-2"],
        "vehicle_type": ["Bus", "Van"],
        "location": ["Saddar", "University Road"],
        "passenger_count": [3, 5],
        "speed_kmh": [40, 50],
        "event_timestamp": [
            "2026-12-01T10:00:00",
            "2026-12-01T11:00:00",
        ],
        "fare_pkr": [50, 70],
        "batch_date": ["2026-12-01", "2026-12-01"],
    })


def test_silver_removes_duplicate_records():
    df = create_test_data()
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

    result = clean_transport_data(df)

    assert len(result) == 2
    assert result["event_id"].is_unique


def test_silver_removes_invalid_speed():
    df = create_test_data()
    df.loc[0, "speed_kmh"] = 250

    result = clean_transport_data(df)

    assert len(result) == 1


def test_silver_removes_negative_passengers():
    df = create_test_data()
    df.loc[0, "passenger_count"] = -5

    result = clean_transport_data(df)

    assert len(result) == 1


def test_silver_removes_negative_fare():
    df = create_test_data()
    df.loc[0, "fare_pkr"] = -50

    result = clean_transport_data(df)

    assert len(result) == 1


def test_silver_removes_missing_values():
    df = create_test_data()
    df.loc[0, "location"] = None

    result = clean_transport_data(df)

    assert len(result) == 1
