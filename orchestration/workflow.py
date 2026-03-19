"""Workflow orchestration module."""

from ingestion.email_handler import receive_email
from processing.extractor import extract_invoice
from processing.validator import validate_invoice
from processing.enrichment import enrich
from decision.decision_engine import decide
from execution.actions import create_invoice_entry, trigger_payment
from audit.logger import log_step, get_logs
from audit.evaluator import evaluate


def run_workflow(raw_email: str, llm, vendor_db: dict, po_db: dict):
    """Run the complete invoice processing workflow.
    
    Args:
        raw_email: Raw email content.
        llm: LLM client for extraction.
        vendor_db: Dictionary of valid vendors.
        po_db: Dictionary of valid PO IDs.
    
    Returns:
        EvaluationResult with accuracy and compliance scores.
    """
    # Ingestion
    event = receive_email(raw_email)

    # Extraction
    invoice = extract_invoice(event["body"], llm)
    log_step("extraction", event, invoice.dict())

    # Validation
    validate_invoice(invoice)
    log_step("validation", invoice.dict(), {"status": "valid"})

    # Enrichment
    context = enrich(invoice, vendor_db, po_db)
    log_step("enrichment", invoice.dict(), context)

    # Decision
    decision = decide(invoice, context)
    log_step("decision", context, decision.dict(), decision.dict(), decision.confidence)

    # Execution
    if decision.approved:
        create_invoice_entry(invoice)
        trigger_payment(invoice)
        log_step("execution", invoice.dict(), {"status": "executed"})
    else:
        log_step("execution", invoice.dict(), {"status": "escalated"})

    # Evaluation
    result = evaluate(get_logs())
    return result
