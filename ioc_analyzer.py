
import re
import ipaddress

def extract_iocs(text):
    candidates = re.findall(
        r"\b(?:\d{1,3}\.){3}\d{1,3}\b", text
    )

    ips = set()

    for candidate in candidates:
        try:
            ips.add(str(ipaddress.ip_address(candidate)))
        except ValueError:
            continue

    return {
        "IP Addresses": sorted(ips),
        "URLs": sorted(set(re.findall(
            r'https?://[^\s<>"\']+', text
        ))),
        "MD5": sorted(set(re.findall(
            r"\b[a-fA-F0-9]{32}\b", text
        ))),
        "SHA1": sorted(set(re.findall(
            r"\b[a-fA-F0-9]{40}\b", text
        ))),
        "SHA256": sorted(set(re.findall(
            r"\b[a-fA-F0-9]{64}\b", text
        )))
    }

if __name__ == "__main__":
    text = input("Enter suspicious text: ")

    results = extract_iocs(text)

    print("\n--- IOC Analysis Results ---")

    for category, values in results.items():
        print(f"{category}: {values}")
