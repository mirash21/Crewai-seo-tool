"""
Logger configuration for SEO Tool with Better Stack LogTail integration
"""

import logging
import os
import sys
from pathlib import Path
from typing import Optional

try:
    from logtail import LogtailHandler
    LOGTAIL_AVAILABLE = True
except ImportError:
    LOGTAIL_AVAILABLE = False


def setup_logger(
    name: str = "seo_tool",
    log_file: Optional[str] = None,
    level: str = "INFO",
    format_str: Optional[str] = None,
    enable_logtail: bool = True
) -> logging.Logger:
    """Setup logger with file, console, and LogTail handlers"""

    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Avoid duplicate handlers
    if logger.handlers:
        logger.handlers.clear()

    if format_str is None:
        format_str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    formatter = logging.Formatter(format_str)

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File handler
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    # Better Stack LogTail handler
    if enable_logtail and LOGTAIL_AVAILABLE:
        source_token = os.getenv('LOGTAIL_SOURCE_TOKEN')
        ingest_host = os.getenv('LOGTAIL_INGEST_HOST', 'in.logs.betterstack.com')

        if source_token:
            try:
                logtail_handler = LogtailHandler(
                    source_token=source_token,
                    host=f'https://{ingest_host}',
                )
                logtail_handler.setFormatter(formatter)
                logger.addHandler(logtail_handler)
                logger.info("Better Stack LogTail integration enabled")
            except Exception as e:
                logger.warning(f"Failed to setup LogTail handler: {e}")
        else:
            logger.info("LOGTAIL_SOURCE_TOKEN not set, skipping LogTail integration")
    elif enable_logtail and not LOGTAIL_AVAILABLE:
        logger.info("logtail-python not installed, skipping LogTail integration")

    return logger


def get_logger(name: str = "seo_tool") -> logging.Logger:
    """Get existing logger or create new one"""
    return logging.getLogger(name)
