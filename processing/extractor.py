"""Data extractor for processing module."""

from models import Invoice


def extract_invoice(text: str, llm) -> Invoice:
    """Extract invoice data from text using LLM with strict JSON output.
    
    Args:
        text: Raw text containing invoice information.
        llm: LLM client with generate_json method.
    
    Returns:
        Invoice object with extracted data.
    """
    response = llm.generate_json(
        prompt=f"Extract invoice fields: {text}",
        schema=Invoice.model_json_schema()
    )
    return Invoice(**response)
