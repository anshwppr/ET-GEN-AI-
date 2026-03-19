"""Context enrichment for processing module."""

from models import Invoice


def enrich(invoice: Invoice, vendor_db: dict, po_db: dict) -> dict:
    """Enrich invoice with context from databases.
    
    Args:
        invoice: Invoice object.
        vendor_db: Dictionary of valid vendors.
        po_db: Dictionary of valid PO IDs.
    
    Returns:
        Context dict with validation flags.
    """
    vendor_valid = invoice.vendor in vendor_db
    po_valid = invoice.po_id in po_db if invoice.po_id else False

    return {
        "vendor_valid": vendor_valid,
        "po_valid": po_valid
    }
