import pandas as pd

from src.transform import clean_transport_data


def test_duplicate_records_are_removed():
    df = pd.DataFrame(
        {
            "event_id": ["PF-1", "PF-1"],
            "vehicle_type": ["Bus", "Bus"],
            "location": ["Saddar", "Saddar"],
            "passenger_count": [3, 3],
            "speed_kmh": [40, 40],
            "event_timestamp": [
                "2026-12-01T10:00:00",
                "2026-12-01T10:00:00",
            ],
            "fare_pkr": [50, 50],
            "batch_date": ["2026-12-01", "2026-12-01"],
        }
    )

    result = clean_transport_data(df)

    assert len(result) == 1


def test_invalid_speed_is_removed():
    df = pd.DataFrame(
        {
            "event_id": ["PF-2"],
            "vehicle_type": ["Bus"],
            "location": ["Saddar"],
            "passenger_count": [3],
            "speed_kmh": [250],
            "event_timestamp": ["2026-12-01T10:00:00"],
            "fare_pkr": [50],
            "batch_date": ["2026-12-01"],
        }
    )

    result = clean_transport_data(df)

    assert result.empty

def test_negative_passenger_count_is_removed():
    df = pd.DataFrame(
        {
            "event_id": ["PF-3"],
            "vehicle_type": ["Bus"],
            "location": ["Saddar"],
            "passenger_count": [-5],
            "speed_kmh": [40],
            "event_timestamp": ["2026-12-01T10:00:00"],
            "fare_pkr": [50],
            "batch_date": ["2026-12-01"],
        }
    )

    result = clean_transport_data(df)

    assert result.empty


def test_negative_fare_is_removed():
    df = pd.DataFrame(
        {
            "event_id": ["PF-4"],
            "vehicle_type": ["Bus"],
            "location": ["Saddar"],
            "passenger_count": [3],
            "speed_kmh": [40],
            "event_timestamp": ["2026-12-01T10:00:00"],
            "fare_pkr": [-50],
            "batch_date": ["2026-12-01"],
        }
    )

    result = clean_transport_data(df)

    assert result.empty


def test_missing_required_value_is_removed():
    df = pd.DataFrame(
        {
            "event_id": ["PF-5"],
            "vehicle_type": ["Bus"],
            "location": ["Saddar"],
            "passenger_count": [None],
            "speed_kmh": [40],
            "event_timestamp": ["2026-12-01T10:00:00"],
            "fare_pkr": [50],
            "batch_date": ["2026-12-01"],
        }
    )

    result = clean_transport_data(df)

    assert result.empty

