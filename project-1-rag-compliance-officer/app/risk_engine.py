from models import RegulatoryChange

KEYWORD_WEIGHTS = {
    "penalty": 40,
    "fine": 40,
    "liability": 45,
    "termination": 30,
    "notice": 20,
    "gdpr": 50,
    "data": 25,
    "confidential": 35,
    "audit": 25,
    "sla": 30,
}

INCREASE_WORDS = ("increase", "increased", "higher", "raised", "more")
DECREASE_WORDS = ("decrease", "decreased", "lower", "reduced", "less")
REMOVE_WORDS = ("removed", "delete", "deleted", "no longer")


def assess_risk(change: RegulatoryChange) -> RegulatoryChange:
    text = f"{change['summary']} {change['old_text']} {change['new_text']}".lower()

    score = 0

    # 1) Base on keywords
    for kw, w in KEYWORD_WEIGHTS.items():
        if kw in text:
            score += w

    # 2) Modifiers (increase/removal tends to be riskier)
    if any(w in text for w in INCREASE_WORDS):
        score += 15
    if any(w in text for w in REMOVE_WORDS):
        score += 20
    if any(w in text for w in DECREASE_WORDS):
        score -= 10  # risk may be lower

    # 3) Clamp score 0..100
    score = max(0, min(100, score))

    # 4) Map score -> level
    if score >= 70:
        level = "high"
    elif score >= 35:
        level = "medium"
    else:
        level = "low"

    change["risk_score"] = score
    change["risk"] = level
    return change