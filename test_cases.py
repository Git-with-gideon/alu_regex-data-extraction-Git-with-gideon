import regex_patterns

def run_tests():
    """
    Runs a series of tests on the regex validation functions and prints the output.
    This file serves as a demonstration of the functions' correct behavior.
    """
    print("--- Running Test Cases ---")
    
    # Test for Email Addresses
    print("\n--- Testing Email Validation ---")
    email_string = "Contact us at info@company.com or support-team@my-domain.co.uk for assistance."
    expected_emails = ['info@company.com', 'support-team@my-domain.co.uk']
    found_emails = regex_patterns.validate_emails(email_string)
    print(f"Input string: '{email_string}'")
    print(f"Found emails: {found_emails}")
    assert found_emails == expected_emails, "Email validation failed!"
    print("Result: Pass")
    
    # Test for URLs
    print("\n--- Testing URL Validation ---")
    url_string = "Visit our website at https://www.example.com or our blog at http://blog.site.org/posts."
    expected_urls = ['https://www.example.com', 'http://blog.site.org/posts']
    found_urls = regex_patterns.validate_urls(url_string)
    print(f"Input string: '{url_string}'")
    print(f"Found URLs: {found_urls}")
    assert found_urls == expected_urls, "URL validation failed!"
    print("Result: Pass")
    
    # Test for Phone Numbers
    print("\n--- Testing Phone Number Validation ---")
    phone_string = "Call me at (123) 456-7890 or 123-456-7890. You can also reach me at 123.456.7890."
    expected_phones = ['(123) 456-7890', '123-456-7890', '123.456.7890']
    found_phones = regex_patterns.validate_phone_numbers(phone_string)
    print(f"Input string: '{phone_string}'")
    print(f"Found phone numbers: {found_phones}")
    assert found_phones == expected_phones, "Phone number validation failed!"
    print("Result: Pass")
    
    # Test for Hashtags
    print("\n--- Testing Hashtag Validation ---")
    hashtag_string = "Check out our new products! #NewArrivals #SummerVibes #2024Season"
    expected_hashtags = ['#NewArrivals', '#SummerVibes', '#2024Season']
    found_hashtags = regex_patterns.validate_hashtags(hashtag_string)
    print(f"Input string: '{hashtag_string}'")
    print(f"Found hashtags: {found_hashtags}")
    assert found_hashtags == expected_hashtags, "Hashtag validation failed!"
    print("Result: Pass")
    
    # Test for Currency Amounts
    print("\n--- Testing Currency Amount Validation ---")
    currency_string = "The total is $1,234.56. Item A costs $19.99, and Item B is $50.00."
    expected_currencies = ['$1,234.56', '$19.99', '$50.00']
    found_currencies = regex_patterns.validate_currency_amounts(currency_string)
    print(f"Input string: '{currency_string}'")
    print(f"Found currency amounts: {found_currencies}")
    assert found_currencies == expected_currencies, "Currency amount validation failed!"
    print("Result: Pass")

    print("\n--- All tests passed! ---")

if __name__ == "__main__":
    run_tests()