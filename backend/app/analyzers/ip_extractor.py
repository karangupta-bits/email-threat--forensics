import re


def extract_ips(email_data):
    ips = []

    for received_header in email_data.get("received", []):
        found_ips = re.findall(
            r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
            received_header
        )

        ips.extend(found_ips)

    return ips