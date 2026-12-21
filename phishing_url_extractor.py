
import re
from urllib.parse import urlparse

def extract_urls(email_text):
    urls = re.findall(
        r'https?://[^\s<>"\']+', email_text
    )

    return sorted(set(urls))

if __name__ == "__main__":
    email_text = input("Paste suspicious email text: ")

    urls = extract_urls(email_text)

    print("\n--- Extracted URLs ---")

    for url in urls:
        print(f"URL: {url}")
        print(f"Domain: {urlparse(url).hostname}")
        print("-" * 40)

    print(f"Total unique URLs: {len(urls)}")
