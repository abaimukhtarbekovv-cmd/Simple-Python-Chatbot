import re
from typing import Tuple

EMAIL_PATTERN = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
PHONE_PATTERN = re.compile(r'(?:\+?\d{1,3}[-.\s]?)?(?:\(?\d{2,4}\)?[-.\s]?)?\d{3,4}[-.\s]?\d{3,4}')


def mask_pii(text: str) -> Tuple[str, bool]:
    masked_text, email_count = EMAIL_PATTERN.subn("[EMAIL]", text)
    masked_text, phone_count = PHONE_PATTERN.subn("[PHONE]", masked_text)
    was_masked = (email_count > 0) or (phone_count > 0)
    return masked_text, was_masked
