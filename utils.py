import re

def extract_emails(text):
    """
    Extracts all email addresses found in the given text using Regex.
    """
    # Standard email regex: name@domain.tld
    email_regex = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return list(set(re.findall(email_regex, text)))

def clean_text(text):
    """
    Basic text cleaning to remove extra whitespaces and non-printable characters.
    """
    return " ".join(text.split())
