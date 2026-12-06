import json
from app.audit_logger import AuditLogger
from app.main import process_customer_request


def test_audit_logging_records_all_governance_events(tmp_path):
    log_file = tmp_path / "audit.log"
    logger = AuditLogger(log_file=str(log_file))

    process_customer_request("Email me at alice@test.com about a loan", logger=logger)

    lines = log_file.read_text(encoding="utf-8").strip().splitlines()
    events = [json.loads(line)["event_type"] for line in lines]

    assert "USER_REQUEST_RECEIVED" in events
    assert "PII_MASKING_TRIGGERED" in events
    assert "HUMAN_REVIEW_REQUESTED" in events
    assert "GOVERNANCE_CONTROL_TRIGGERED" in events
    assert "alice@test.com" not in log_file.read_text(encoding="utf-8")


def test_audit_logging_ai_response_event(tmp_path):
    log_file = tmp_path / "audit_normal.log"
    logger = AuditLogger(log_file=str(log_file))

    process_customer_request("What are your support hours?", logger=logger)

    lines = log_file.read_text(encoding="utf-8").strip().splitlines()
    events = [json.loads(line)["event_type"] for line in lines]

    assert "USER_REQUEST_RECEIVED" in events
    assert "AI_RESPONSE_GENERATED" in events
