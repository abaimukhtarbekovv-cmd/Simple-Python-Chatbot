from app.human_review import check_human_oversight
from app.main import process_customer_request


def test_loan_request_triggers_human_review():
    result = check_human_oversight("Should this customer receive a loan?")
    assert result["status"] == "PENDING REVIEW"
    assert result["response"] == "This request requires human review."


def test_end_to_end_human_review_flow(tmp_path):
    from app.audit_logger import AuditLogger
    logger = AuditLogger(log_file=str(tmp_path / "test_audit.log"))
    response = process_customer_request("Can you approve my mortgage loan?", logger=logger)
    assert response["status"] == "PENDING REVIEW"
    assert "human review" in response["response"].lower()


def test_standard_request_approved():
    result = check_human_oversight("Where can I find my invoice?")
    assert result["status"] == "APPROVED_FOR_AI"
