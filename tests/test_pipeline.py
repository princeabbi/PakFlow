
from src.pipeline import run_pipeline


def test_complete_pipeline_runs_successfully(monkeypatch):
    steps = []

    monkeypatch.setattr(
        "src.pipeline.generate_all_batches",
        lambda: steps.append("generate")
    )

    monkeypatch.setattr(
        "src.pipeline.ingest_to_bronze",
        lambda: steps.append("bronze")
    )

    monkeypatch.setattr(
        "src.pipeline.transform_to_silver",
        lambda: steps.append("silver")
    )

    monkeypatch.setattr(
        "src.pipeline.transform_to_gold",
        lambda: steps.append("gold")
    )

    run_pipeline()

    assert steps == [
        "generate",
        "bronze",
        "silver",
        "gold"
    ]
