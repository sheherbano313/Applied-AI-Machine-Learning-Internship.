def check_sensitive_attributes(candidate: dict) -> list[str]:
    """Identify sensitive attributes that should not affect job ranking."""

    sensitive_attributes = [
        "gender",
        "age",
        "religion",
        "ethnicity",
        "marital_status",
        "disability",
        "nationality",
        "photo",
        "date_of_birth",
    ]

    return [
        attribute
        for attribute in sensitive_attributes
        if attribute in candidate
    ]