# register_pattern_demo

A lightweight demonstration of a plugin-friendly data export pipeline. Exporter functions register themselves with a central registry via decorators, and the application dispatches data to the appropriate exporter at runtime. The project also showcases the use of Loguru to provide structured logging around exporter execution.

## Highlights

- Decorator-based registry (`register.register_exporter`) with thread-safe reads/writes.
- Cross-cutting logging support via `logging.logged`, powered by Loguru.
- Example JSON, XML, and CSV exporters in `register_functions.py` ready to extend.
- Clear error signals when registering duplicates or requesting unknown formats.

## Getting Started

### Requirements

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (recommended) or `pip`

### Installation

Using uv (recommended):

```bash
uv sync
```

Using pip:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r <(uv pip compile pyproject.toml)
```

> Tip: This repository is configured as a uv workspace. If you only want the top-level project, run commands from `register_pattern_demo/`.

## Running the Demo

Once dependencies are installed, execute the sample app:

```bash
uv run python main.py
# or
python main.py
```

The script in `main.py` will:

1. Create a sample payload.
2. Export it as JSON, XML, and CSV.
3. List the available exporters.
4. Unregister the XML exporter and show the updated registry.
5. Emit structured logs for every exporter invocation.

Example output (truncated):

```text
2024-01-01 12:00:00.123 | INFO     | register:export_data:... - Exporting with format='json' via 'export_to_json'
{"name": "Alice", "age": 30, "city": "New York"}
...
```

## Registering Your Own Exporter

Create a function that accepts a `dict` payload, decorate it, and import it somewhere during startup so the decorator executes:

```python
from logging import logged
from register import register_exporter

@register_exporter("yaml")
@logged
def export_to_yaml(data: dict[str, object]) -> None:
    print("name: {}\nage: {}\ncity: {}".format(data["name"], data["age"], data["city"]))
```

Call the exporter via `register.export_data("yaml", payload)` once it is registered. Set `replace=True` in `@register_exporter` if you intentionally override an existing format key.

## Project Layout

```text
.
├── main.py                # Demo entry point
├── register.py            # Registry API and thread-safe bookkeeping
├── register_functions.py  # Built-in exporters registered at import time
├── logging.py             # Loguru logger configuration + decorator
├── errors.py              # Custom exception types
├── my_types.py            # Type aliases for exporter signatures
└── pyproject.toml         # Project metadata and dependencies
```

## API Quick Reference

- `register.register_exporter(fmt, replace=False)`: Decorator to register an exporter for `fmt`.
- `register.unregister_exporter(fmt)`: Remove an exporter; returns `True` if it existed.
- `register.list_exporters()`: Return the known format keys (lowercased).
- `register.export_data(fmt, data)`: Run the exporter for `fmt`, raising `UnknownExporterError` if none is registered.
- `logging.logged`: Decorator that wraps exporters with before/after Loguru messages.
- `errors.DuplicateExporterError` / `errors.UnknownExporterError`: Raised for duplicate registrations or missing exporters.

## Next Steps

- Replace the demo `print` statements with real IO (write to disk, push to an API, etc.).
- Add automated tests that exercise custom exporters and failure scenarios.
- Package exporters as installable plugins if you intend to distribute them separately.
