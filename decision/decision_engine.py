"""Decision engine module."""

from models import Decision


def decide(invoice, context: dict) -> Decision:
    """Make approval decision using hybrid rules + AI-ready logic.
    
    Args:
        invoice: Invoice object.
        context: Enrichment context dict.
    
    Returns:
        Decision object with approval status, reason, and confidence.
    """
    if not context["vendor_valid"]:
        return Decision(approved=False, reason="Invalid vendor", confidence=0.95)

    if invoice.amount < 10000 and context["po_valid"]:
        return Decision(approved=True, reason="Auto-approved", confidence=0.9)

    return Decision(approved=False, reason="Needs manual review", confidence=0.6)
