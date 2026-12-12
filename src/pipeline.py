import logging
import sys

import extract_coinbase
import extract_tiingo
import run_validation
import transform
from logging_setup import setup_logging

logger = logging.getLogger(__name__)

# Order matters: each step reads what the previous one wrote
STEPS = [extract_tiingo, extract_coinbase, run_validation, transform]


def main() -> int:
    """Run every pipeline step in order. Stop at the first failure so bad data never reaches clean."""
    setup_logging()
    for step in STEPS:
        logger.info("Running %s", step.__name__)
        if step.main() != 0:
            logger.error("Pipeline stopped: %s failed", step.__name__)
            return 1
    logger.info("Pipeline finished")
    return 0


if __name__ == "__main__":
    sys.exit(main())
