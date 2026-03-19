"""Audit evaluator module."""

from models import EvaluationResult


def evaluate(logs: list) -> EvaluationResult:
    """Evaluate audit logs for accuracy and compliance.
    
    Args:
        logs: List of audit log entries.
    
    Returns:
        EvaluationResult with scores and risk flag.
    """
    correct = 0
    total = len(logs)

    for log in logs:
        if log["decision"]:
            if log["decision"].get("approved") == True:
                correct += 1

    accuracy = correct / total if total > 0 else 0

    return EvaluationResult(
        accuracy_score=accuracy,
        compliance_score=1.0,  # placeholder
        risk_flag=accuracy < 0.7
    )
