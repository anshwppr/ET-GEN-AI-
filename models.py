"""Data models with strict schemas."""

from pydantic import BaseModel, Field
from typing import Optional


class Invoice(BaseModel):
    """Invoice data model with strict schema."""
    invoice_id: str
    vendor: str
    amount: float
    due_date: str
    po_id: Optional[str] = None


class Decision(BaseModel):
    """Decision output model."""
    approved: bool
    reason: str
    confidence: float


class AuditLog(BaseModel):
    """Audit log entry model."""
    step: str
    input: dict
    output: dict
    decision: Optional[dict] = None
    confidence: Optional[float] = None
    timestamp: str


class EvaluationResult(BaseModel):
    """Evaluation result model."""
    accuracy_score: float
    compliance_score: float
    risk_flag: bool
