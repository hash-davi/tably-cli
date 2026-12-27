import logging
from typing import Any


def log_object(level: int, message: str, logger: logging.Logger, object: Any):
    logger.log(level, f"{message}\n{object}")


def log_separator(logger: logging.Logger, amount: int):
    logger.info(f"{'-' * amount}\n")
