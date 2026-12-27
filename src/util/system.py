import logging
import sys


def exit_program(logger: logging.Logger, exit_code: int = 0):
    logger.info("Exiting program...")
    sys.exit(exit_code)
