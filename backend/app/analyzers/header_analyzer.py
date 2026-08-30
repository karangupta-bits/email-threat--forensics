def analyze_headers(email_data):
    findings = []

    sender = email_data.get("from")
    reply_to = email_data.get("reply_to")
    return_path = email_data.get("return_path")

    if sender and reply_to and sender != reply_to:
        findings.append({
            "type": "reply_to_mismatch",
            "severity": "medium",
            "message": "Reply-To address differs from the sender address."
        })

    if sender and return_path:
        sender_domain = sender.split("@")[-1].replace(">", "").strip()
        return_domain = return_path.split("@")[-1].replace(">", "").strip()

        if sender_domain.lower() != return_domain.lower():
            findings.append({
                "type": "return_path_mismatch",
                "severity": "medium",
                "message": "Return-Path domain differs from sender domain."
            })

    return findings