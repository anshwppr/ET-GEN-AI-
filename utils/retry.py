"""Retry utility module."""

import time


def retry(func, attempts: int = 3):
    """Retry a function with exponential backoff.
    
    Args:
        func: Function to retry.
        attempts: Number of retry attempts.
    
    Returns:
        Result of the function if successful.
    
    Raises:
        Exception: If all attempts fail.
    """
    for i in range(attempts):
        try:
            return func()
        except Exception:
            time.sleep(2 ** i)
    raise Exception("Failed after retries")
