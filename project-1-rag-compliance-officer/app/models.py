from typing import TypedDict, Literal

ChangeType = Literal["added", "removed", "modified"]
RiskLevel = Literal["low", "medium", "high"]
Status = Literal["pending", "approved", "rejected"]

class RegulatoryChange(TypedDict):
    id: str
    section: str
    change_type: ChangeType
    summary: str
    risk: RiskLevel
    status: Status