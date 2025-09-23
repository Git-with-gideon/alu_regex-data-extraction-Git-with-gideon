import re

def validate_emails(text):
    """
    Validates and extracts all valid email addresses from a given string.
    
    The regex pattern covers standard email formats like user@domain.com,
    including those with subdomains and special characters in the username.
    It handles formats such as:
    - user@example.com
    - firstname.lastname@company.co.uk
    """
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)

def validate_urls(text):
    """
    Validates and extracts all URLs from a given string.

    The regex pattern matches URLs that start with 'http' or 'https',
    followed by a domain name and an optional path.
    It handles formats such as:
    - https://www.example.com
    - https://subdomain.example.org/page
    """
    pattern = r'https?:\/\/[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:\/[^\s]*)?'
    urls = re.findall(pattern, text)
    return [url.rstrip('.,') for url in urls]

def validate_phone_numbers(text):
    """
    Validates and extracts all phone numbers from a given string.

    The regex pattern is designed to capture multiple common phone number formats,
    including those with parentheses, hyphens, and periods.
    It handles formats such as:
    - (123) 456-7890
    - 123-456-7890
    - 123.456.7890
    """
    # The pattern uses groups and optional non-capturing groups
    # to account for the different separators.
    pattern = r'(\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4})'
    return re.findall(pattern, text)

def validate_hashtags(text):
    """
    Validates and extracts all hashtags from a given string.

    The regex pattern matches the '#' symbol followed by one or more
    word characters (letters, numbers, or underscore).
    It handles formats such as:
    - #example
    - #ThisIsAHashtag
    """
    pattern = r'#\w+'
    return re.findall(pattern, text)

def validate_currency_amounts(text):
    """
    Validates and extracts all currency amounts from a given string.

    The regex pattern specifically targets dollar amounts, including those with
    commas for thousands and two decimal places.
    It handles formats such as:
    - $19.99
    - $1,234.56
    """
    # The pattern matches a dollar sign, followed by one or more digits,
    # optionally followed by commas and three digits, and an optional decimal part.
    pattern = r'\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?'
    return re.findall(pattern, text)
