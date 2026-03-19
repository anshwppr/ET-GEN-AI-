"""Data validator for processing module."""

from models import Invoice


def validate_invoice(invoice: Invoice) -> bool:
    """Validate invoice data.
    
    Args:
        invoice: Invoice object to validate.
    
    Returns:
        True if valid.
    
    Raises:
        ValueError: If validation fails.
    """
    if invoice.amount <= 0:
        raise ValueError("Invalid amount")
    if not invoice.vendor:
        raise ValueError("Missing vendor")
    return True
