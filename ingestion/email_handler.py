"""Email handler for ingestion module."""


def receive_email(raw_email: str) -> dict:
    """Process incoming email and convert to internal event.
    
    Args:
        raw_email: Raw email content as string.
    
    Returns:
        Event dict with source and body.
    """
    return {
        "source": "email",
        "body": raw_email
    }
