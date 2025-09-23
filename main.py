import regex_patterns

def main():
    """
    Main function to run the interactive Regex Data Validator.
    Presents a menu to the user and calls the appropriate validation
    function based on their choice.
    """
    print("-------------------------------------")
    print("Welcome to the Regex Data Validator!")
    print("Select a data type to validate:")
    print("1. Email Addresses")
    print("2. URLs")
    print("3. Phone Numbers")
    print("4. Hashtags")
    print("5. Currency Amounts")
    print("6. Exit")
    print("-------------------------------------")

    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))

            if choice == 1:
                input_str = input("Enter a string to validate: ")
                found = regex_patterns.validate_emails(input_str)
                print(f"Valid Emails found: {found}")
            elif choice == 2:
                input_str = input("Enter a string to validate: ")
                found = regex_patterns.validate_urls(input_str)
                print(f"Valid URLs found: {found}")
            elif choice == 3:
                input_str = input("Enter a string to validate: ")
                found = regex_patterns.validate_phone_numbers(input_str)
                print(f"Valid Phone Numbers found: {found}")
            elif choice == 4:
                input_str = input("Enter a string to validate: ")
                found = regex_patterns.validate_hashtags(input_str)
                print(f"Valid Hashtags found: {found}")
            elif choice == 5:
                input_str = input("Enter a string to validate: ")
                found = regex_patterns.validate_currency_amounts(input_str)
                print(f"Valid Currency Amounts found: {found}")
            elif choice == 6:
                print("Thank you for using the validator! Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number between 1 and 6.")
            
            print("\n")
            another = input("Do you want to validate another string? (yes/no): ").strip().lower()
            if another != 'yes':
                print("Thank you for using the validator! Goodbye!")
                break
        except ValueError:
            print("Invalid input. Please enter a number from the menu.")
            
if __name__ == "__main__":
    main()
