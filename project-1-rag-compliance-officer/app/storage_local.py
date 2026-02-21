import json
from pathlib import Path
from datetime import datetime
from typing import Any


def save_json(data: Any, path: str) -> None:
    report = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "changes": data
    }

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)

    with p.open("w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)