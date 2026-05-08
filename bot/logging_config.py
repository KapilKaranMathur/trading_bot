"""
Logging configuration for the Trading Bot.

Sets up structured logging with dual output:
  - File handler: writes all levels (DEBUG+) to logs/trading_bot.log
  - Console handler: streams INFO+ to stdout

Log format: [TIMESTAMP] [LEVEL] [MODULE] - message
"""

import logging
import os


# Resolve the logs directory relative to the project root
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LOG_DIR = os.path.join(_PROJECT_ROOT, "logs")
_LOG_FILE = os.path.join(_LOG_DIR, "trading_bot.log")

# Ensure logs directory exists
os.makedirs(_LOG_DIR, exist_ok=True)

# Shared log format
_LOG_FORMAT = "[%(asctime)s] [%(levelname)s] [%(name)s] - %(message)s"
_DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Track whether the root trading_bot logger has been configured
_configured = False


def get_logger(name: str) -> logging.Logger:
    """
    Return a configured logger with the given name.

    On first invocation the root 'trading_bot' logger is set up with:
      • A FileHandler  (DEBUG+)  → logs/trading_bot.log
      • A StreamHandler (INFO+)  → console

    Subsequent calls simply return a child logger under the same hierarchy.

    Args:
        name: Logical module name (e.g. 'client', 'orders').

    Returns:
        A logging.Logger instance namespaced under 'trading_bot.<name>'.
    """
    global _configured

    if not _configured:
        root_logger = logging.getLogger("trading_bot")
        root_logger.setLevel(logging.DEBUG)

        # Prevent duplicate handlers if get_logger is called multiple times
        if not root_logger.handlers:
            formatter = logging.Formatter(_LOG_FORMAT, datefmt=_DATE_FORMAT)

            # File handler — captures everything (DEBUG and above)
            file_handler = logging.FileHandler(_LOG_FILE, encoding="utf-8")
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(formatter)
            root_logger.addHandler(file_handler)

            # Console handler — INFO and above only
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)
            console_handler.setFormatter(formatter)
            root_logger.addHandler(console_handler)

        _configured = True

    return logging.getLogger(f"trading_bot.{name}")
