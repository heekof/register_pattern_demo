from functools import wraps

from loguru import logger

from my_types import Data, Exporter


# === Cross-cutting concern: logging wrapper with Loguru ===
def logged(func: Exporter) -> Exporter:
    @wraps(func)
    def wrapper(data: Data) -> None:
        logger.debug("Begin exporter '{}'", func.__name__)
        func(data)
        logger.debug("End exporter '{}'", func.__name__)
    return wrapper