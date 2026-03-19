"""Audit logger module."""

from datetime import datetime
from typing import Optional

logs = []


def log_step(step: str, input_data: dict, output_data: dict, 
             decision: Optional[dict] = None, confidence: Optional[float] = None) -> dict:
    """Log an audit step.
    
    Args:
        step: Name of the step being logged.
        input_data: Input data for the step.
        output_data: Output data from the step.
        decision: Optional decision dict.
        confidence: Optional confidence score.
    
    Returns:
        Log entry dict.
    """
    log = {
        "step": step,
        "input": input_data,
        "output": output_data,
        "decision": decision,
        "confidence": confidence,
        "timestamp": str(datetime.now())
    }
    logs.append(log)
    return log


def get_logs() -> list:
    """Retrieve all audit logs.
    
    Returns:
        List of all log entries.
    """
    return logs


def clear_logs() -> None:
    """Clear all audit logs."""
    logs.clear()
