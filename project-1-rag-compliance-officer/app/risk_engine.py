def assess_risk(change):
    summary = change["summary"].lower()

    if "penalty" in summary and "increase" in summary:
        change["risk"] = "high"
    elif "penalty" in summary:
        change["risk"] = "medium"
    else:
        change["risk"] = "low"

    return change