
import logging

from src.generate_data import generate_all_batches
from src.ingestion.bronze import ingest_to_bronze
from src.transformation.silver import transform_to_silver
from src.transformation.gold import transform_to_gold

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def run_pipeline():
    logging.info("================================")
    logging.info("       PAKFLOW PIPELINE")
    logging.info("================================")

    try:
        logging.info("STEP 1: Generating transport data")
        generate_all_batches()

        logging.info("STEP 2: Ingesting data into Bronze")
        ingest_to_bronze()

        logging.info("STEP 3: Cleaning data into Silver")
        transform_to_silver()

        logging.info("STEP 4: Generating Gold analytics")
        transform_to_gold()

        logging.info("================================")
        logging.info("PAKFLOW PIPELINE COMPLETED!")
        logging.info("================================")

    except Exception:
        logging.exception("PakFlow pipeline failed.")
        raise


if __name__ == "__main__":
    run_pipeline()
