
import pandas as pd

from src.transformation import gold


def test_gold_creates_correct_daily_summary(tmp_path, monkeypatch):
    silver_dir = tmp_path / "silver"
    gold_dir = tmp_path / "gold"

    monkeypatch.setattr(gold, "SILVER_DIR", silver_dir)
    monkeypatch.setattr(gold, "GOLD_DIR", gold_dir)

    batch_dir = silver_dir / "batch_date=2026-12-01"
    batch_dir.mkdir(parents=True)

    df = pd.DataFrame({
        "event_id": ["PF-1", "PF-2", "PF-3"],
        "batch_date": ["2026-12-01"] * 3,
        "passenger_count": [3, 5, 2],
        "speed_kmh": [40, 50, 60],
        "fare_pkr": [50, 70, 30],
    })

    df.to_parquet(batch_dir / "transport.parquet", index=False)

    gold.transform_to_gold()

    result = pd.read_parquet(
        gold_dir / "transport_daily_summary.parquet"
    )

    assert result.iloc[0]["total_records"] == 3
    assert result.iloc[0]["total_passengers"] == 10
    assert result.iloc[0]["average_speed_kmh"] == 50
    assert result.iloc[0]["total_fare_pkr"] == 150


def test_gold_handles_missing_silver_data(tmp_path, monkeypatch):
    silver_dir = tmp_path / "silver"
    gold_dir = tmp_path / "gold"

    monkeypatch.setattr(gold, "SILVER_DIR", silver_dir)
    monkeypatch.setattr(gold, "GOLD_DIR", gold_dir)

    gold.transform_to_gold()

    assert not (gold_dir / "transport_daily_summary.parquet").exists()
