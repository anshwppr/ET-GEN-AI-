"""Execution actions module."""

from models import Invoice


def create_invoice_entry(invoice: Invoice) -> None:
    """Create invoice entry in ERP system.
    
    Args:
        invoice: Invoice object to create.
    """
    print(f"ERP: Invoice {invoice.invoice_id} created")


def trigger_payment(invoice: Invoice) -> None:
    """Trigger payment for approved invoice.
    
    Args:
        invoice: Invoice object.
    """
    print(f"Payment triggered for {invoice.amount}")
