import dns.resolver


def get_spf_record(domain):
    try:
        answers = dns.resolver.resolve(domain, "TXT")

        spf_records = []

        for record in answers:
            text = b"".join(record.strings).decode()

            if text.startswith("v=spf1"):
                spf_records.append(text)

        if not spf_records:
            return {
                "status": "none",
                "domain": domain,
                "record": None,
                "message": "No SPF record found."
            }

        return {
            "status": "found",
            "domain": domain,
            "record": spf_records[0],
            "message": "SPF record found."
        }

    except Exception as e:
        return {
            "status": "error",
            "domain": domain,
            "record": None,
            "message": str(e)
        }