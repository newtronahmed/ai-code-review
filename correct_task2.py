import re 
from typing import List

EMAIL_PATTERN = re.compile(
    r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$',
    re.IGNORECASE
)

def count_valid_emails(emails: List[str]) -> int:
    """
    Count the number of valid email addresses in a list.

    Validation rules:
    - Must be a string.
    - Must match EMAIL_PATTERN.
    - Emails are case-insensitive.

    Args:
        emails: List of email strings.

    Returns:
        Number of valid email addresses.

    Raises:
        TypeError: If `emails` is not a list or contains non-string entries.
    """
    if not isinstance(emails, list):
        raise TypeError("emails must be a list")
    count = 0
    for idx, email in enumerate(emails):
        if not isinstance(email, str):
            raise TypeError(f"email at index {idx} must be a string")
        if  EMAIL_PATTERN.match(email.strip()):
            count += 1
    return count