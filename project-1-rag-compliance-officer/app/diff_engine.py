from typing import List
from models import RegulatoryChange


def compute_diff(old_text: str, new_text: str) -> List[RegulatoryChange]:
    old_lines = [l.strip() for l in old_text.splitlines() if l.strip()]
    new_lines = [l.strip() for l in new_text.splitlines() if l.strip()]

    changes: List[RegulatoryChange] = []
    max_len = max(len(old_lines), len(new_lines))

    for i in range(max_len):
        old_line = old_lines[i] if i < len(old_lines) else ""
        new_line = new_lines[i] if i < len(new_lines) else ""

        if old_line == new_line:
            continue

        section = f"Line {i+1}"

        if old_line == "":
            change_type = "added"
            summary = f"Added: {new_line}"
        elif new_line == "":
            change_type = "removed"
            summary = f"Removed: {old_line}"
        else:
            change_type = "modified"
            summary = f"Changed: '{old_line}' -> '{new_line}'"

        changes.append(
    {
        "id": str(len(changes) + 1),
        "section": section,
        "change_type": change_type,
        "summary": summary,
        "risk": "medium",
        "risk_score": 0,
        "status": "pending",
        "old_text": old_line,
        "new_text": new_line,
    }
)

    return changes