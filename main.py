import sys

import register_functions  # type: ignore # noqa: F401 to ensure exporters are registered
from my_types import Data

#from my_logging import logger
from register import export_data, list_exporters, logger, unregister_exporter


def main():
    logger.remove()
    logger.add(sys.stderr, level="DEBUG", backtrace=False, diagnose=False)

    sample: Data = {"name": "Alice", "age": 30, "city": "New York"}
    
    for fmt in ("json", "XML", "csv","csv"):
        export_data(fmt, sample)

    list_exporters()

    unregister_exporter("xml")

    list_exporters()

    export_data("json", sample)

    logger.warning("Demo complete.")

if __name__ == "__main__":
    main()
