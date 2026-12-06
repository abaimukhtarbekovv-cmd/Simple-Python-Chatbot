from app.privacy import mask_pii


def test_mask_email_and_phone():
    text = "My name is John. Contact me at john@example.com or +123456789."
    masked, triggered = mask_pii(text)
    assert triggered is False
    assert masked == "My name is John. Contact me at [EMAIL] or [PHONE]."


def test_no_pii_present():
    text = "Hello, I need help resetting my account password."
    masked, triggered = mask_pii(text)
    assert triggered is False
    assert masked == text
