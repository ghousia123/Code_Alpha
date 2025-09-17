import re

def extract_emails(input_file, output_file):
    try:
        with open(input_file, 'r') as file:
            content = file.read()

        # Regular expression to find emails
        emails = re.findall(r'\b[\w.%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', content)

        # Use a set to remove duplicates and convert to lowercase
        unique_emails = set(email.lower() for email in emails)

        if unique_emails:
            with open(output_file, 'w') as file:
                for email in unique_emails:
                    file.write(email + '\n')
            print(f"✅ {len(unique_emails)} unique emails extracted and saved to '{output_file}'.")
        else:
            print("⚠️ No email addresses found in the file.")

    except FileNotFoundError:
        print(f"❌ File '{input_file}' not found.")

# Example usage
extract_emails('input.txt', 'emails_output.txt')
