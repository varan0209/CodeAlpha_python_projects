import re
import os

def extract_emails_from_file(input_path, output_path):
    """
    Read text from the input file, find all email addresses,
    and write them to the output file (one per line).
    """

    
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    
    with open(input_path, "r", encoding="utf-8") as f:
        text = f.read()

 
    emails = re.findall(email_pattern, text)

   
    unique_emails = sorted(set(emails))

    
    with open(output_path, "w", encoding="utf-8") as f:
        for email in unique_emails:
            f.write(email + "\n")

    print(f"✅ Found {len(unique_emails)} unique email(s).")
    print(f"✅ Emails saved to: {output_path}")


def main():
    print("========== Email Extractor Automation ==========\n")


    input_path = input("Enter the path of the input .txt file: ").strip()

    if not os.path.isfile(input_path):
        print("❌ The input file does not exist. Please check the path and try again.")
        return


    output_path = input("Enter the output file name (e.g., emails_output.txt): ").strip()
    if not output_path:
        output_path = "emails_output.txt"  

    try:
        extract_emails_from_file(input_path, output_path)
    except Exception as e:
        print("❌ An error occurred while processing the files.")
        print("Details:", e)


if __name__ == "__main__":
    main()
