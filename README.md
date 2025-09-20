### **Project Overview**

[cite\_start]This project, titled "ALU Regex Data Extraction," is a solution to the "Formative One - Regex Onboarding Hackathon" assignment[cite: 2, 3]. [cite\_start]The goal is to develop a Python application that uses Regular Expressions (Regex) to accurately validate and extract specific data types from text strings[cite: 29]. [cite\_start]The application provides an interactive command-line interface, allowing a user to select a data type and test its validation with a provided input[cite: 31]. [cite\_start]The project focuses on creating robust Regex patterns that handle various formats and edge cases to ensure data integrity[cite: 74].

-----

### **Implemented Data Types**

[cite\_start]I have implemented at least four of the eight required data type validations[cite: 32]. My solution includes:

  * [cite\_start]**Email addresses:** The Regex pattern can validate common email formats, such as `user@example.com` and `firstname.lastname@company.co.uk`[cite: 34, 35].
  * [cite\_start]**URLs:** The pattern successfully identifies URLs with different structures, including `https://www.example.com` and those with subdomains or paths like `https://subdomain.example.org/page`[cite: 37, 38].
  * [cite\_start]**Phone numbers:** The solution handles a variety of phone number formats, including `(123) 456-7890`, `123-456-7890`, and `123.456.7890`[cite: 40, 41, 42].
  * [cite\_start]**Hashtags:** The pattern correctly validates hashtags, whether they are single-word (`#example`) or contain multiple words with camel casing (`#ThisIsAHashtag`)[cite: 54, 55].

-----

### **Setup and Running Instructions**

To run this project, you need a basic Python environment on your machine.

**Prerequisites:**

  * Python 3.x installed.

**Setup:**

1.  **Clone the Repository:** Open your terminal and clone the GitHub repository with the following command:
    ```bash
    git clone https://github.com/Git-with-gideon/alu_regex-data-extraction-Git-with-gideon.git
    ```
2.  **Navigate to the Project Directory:** Change your current directory to the cloned repository:
    ```bash
    cd alu_regex-data-extraction-Git-with-gideon
    ```
    Your project folder should now contain the `regex.py` file.
3.  **Run the Script:** Execute the Python script using the following command:
    ```bash
    python regex.py
    ```
4.  **Use the Validator:** The program will present a menu of data types to validate. Enter your choice (1-8) and then the string you want to validate. The program will tell you if the input is valid or invalid. [cite\_start]You can continue validating different types until you choose to exit[cite: 74].
