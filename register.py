from __future__ import annotations

from collections.abc import Callable
from threading import RLock

from errors import DuplicateExporterError, UnknownExporterError
from my_logging import logger
from my_types import Data, Exporter

# === State ===
_exporters: dict[str, Exporter] = {}
_lock = RLock()


# === Helpers ===
def _normalize(fmt: str) -> str:
    key = fmt.strip()
    if not key:
        raise ValueError("Format key is empty")
    return key.casefold()


# === API ===
def register_exporter(fmt: str, *, replace: bool = False) -> Callable[[Exporter], Exporter]:
    """
    Decorator to register an exporter for a format key.
    Set replace=True to overwrite an existing exporter.
    """
    key = _normalize(fmt)

    def decorator(func: Exporter) -> Exporter:
        with _lock:
            if key in _exporters and not replace:
                raise DuplicateExporterError(f"Exporter already registered: {fmt}")
            if key in _exporters and replace:
                logger.warning("Replacing exporter for format '{}'", fmt)
            _exporters[key] = func
            logger.debug("Registered exporter '{}' for format '{}'", func.__name__, key)
        return func

    return decorator


def unregister_exporter(fmt: str) -> bool:
    """Remove an exporter. Returns True if it existed."""
    key = _normalize(fmt)
    with _lock:
        removed = _exporters.pop(key, None) is not None
    if removed:
        logger.debug("Unregistered exporter for format '{}'", key)
    return removed


def list_exporters() -> tuple[str, ...]:
    """Return registered format keys."""
    with _lock:
        keys = tuple(sorted(_exporters.keys()))
    logger.debug("Available exporters: {}", keys)
    return keys


def export_data(fmt: str, data: Data) -> None:
    """Dispatch to the exporter for `fmt`."""
    key = _normalize(fmt)
    with _lock:
        exporter = _exporters.get(key)
    if exporter is None:
        raise UnknownExporterError(f"No exporter found for format: {fmt}")
    logger.info("Exporting with format='{}' via '{}'", key, exporter.__name__)
    exporter(data)
    logger.success("Export complete for format='{}'", key)


