from __future__ import annotations

from typing import Any, Callable

# === Types ===
type Data = dict[str, Any]
type Exporter = Callable[[Data], None]