# backend/app/core/logging_config.py
import logging
import sys

def setup_logging() -> None:
    """
    Configures the root logger for the application.
    Ensures that all modules, including Uvicorn and FastAPI, 
    use a consistent format.
    """
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"

    # Configure root logger
    logging.basicConfig(
        level=logging.INFO,
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    # Adjust external library log levels to prevent spam
    logging.getLogger("uvicorn.access").setLevel(logging.INFO)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("openai").setLevel(logging.WARNING)

    logger = logging.getLogger(__name__)
    logger.info("Enterprise logging configured successfully.")