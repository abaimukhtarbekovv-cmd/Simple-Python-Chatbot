from typing import Dict

SENSITIVE_KEYWORDS = [
    "loan", "credit", "refund", "lawsuit", "legal",
    "medical", "diagnosis", "mortgage", "approve", "transfer money"
]


def check_human_oversight(user_input: str) -> Dict[str, str]:
    lowered = user_input.lower()
    for keyword in SENSITIVE_KEYWORDS:
        if keyword in lowered:
            return {
                "status": "PENDING REVIEW",
                "reason": f"Triggered sensitive keyword: '{keyword}'",
                "response": "This request requires human review."
            }
    return {
        "status": "APPROVED_FOR_AI",
        "reason": "No high-risk triggers detected",
        "response": ""
    }
