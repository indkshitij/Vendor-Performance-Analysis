import os
import logging
from typing import Optional

# Default log directory
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)


def get_logger(
    name: str,
    level: int = logging.INFO,
    log_dir: str = LOG_DIR,
    console: bool = False
) -> logging.Logger:
    """
    Create and return a configured logger.

    Parameters:
    - name (str): Logger name and log file name
    - level (int): Logging level (default: INFO)
    - log_dir (str): Directory to store log files
    - console (bool): Whether to also log to console

    Returns:
    - logging.Logger
    """

    log_file = os.path.join(log_dir, f"{name}.log")
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False  # Prevent duplicate root logs

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        # File handler
        file_handler = logging.FileHandler(log_file, mode="a")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Optional console handler
        if console:
            console_handler = logging.StreamHandler()
            console_handler.setFormatter(formatter)
            logger.addHandler(console_handler)

    return logger

# import os
# import logging

# LOG_DIR = "logs"
# os.makedirs(LOG_DIR, exist_ok=True)

# def get_logger(script_name: str):
#     """
#     Returns a logger with a file named after the script.
#     Example: get_logger("vendor_summary") -> logs/vendor_summary.log
#     """
#     log_file = os.path.join(LOG_DIR, f"{script_name}.log")

#     logger = logging.getLogger(script_name)
#     logger.setLevel(logging.DEBUG)

#     # Avoid duplicate handlers
#     if not logger.handlers:
#         file_handler = logging.FileHandler(log_file, mode="a")
#         formatter = logging.Formatter(
#             "%(asctime)s - %(levelname)s - %(message)s"
#         )
#         file_handler.setFormatter(formatter)
#         logger.addHandler(file_handler)

#     return logger
