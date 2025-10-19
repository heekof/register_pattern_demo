import json

from my_logging import logged
from my_types import Data
from register import register_exporter


# === Example exporters ===
@register_exporter("json", replace=True)
@logged
def export_to_json(data: Data) -> None:
    # demo output; replace with real IO
    print(json.dumps(data, ensure_ascii=False))


@register_exporter("xml", replace=True)
@logged
def export_to_xml(data: Data) -> None:
    # demo placeholder; use a real XML lib in production
    print(f"<root>{data}</root>")


@register_exporter("csv", replace=True)
@logged
def export_to_csv(data: Data) -> None:
    if not data:
        print("")
        return
    headers = ",".join(data.keys())
    row = ",".join(map(str, data.values()))
    print(headers)
    print(row)
