# === Errors ===
class DuplicateExporterError(ValueError):
    """Raised when an exporter is registered twice for the same format."""


class UnknownExporterError(LookupError):
    """Raised when no exporter exists for the requested format."""