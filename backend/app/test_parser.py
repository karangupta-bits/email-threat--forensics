from app.analyzers.email_parser import parse_email
from app.analyzers.ip_extractor import extract_ips
from app.analyzers.header_analyzer import analyze_headers


file_path = "../samples/suspicious/test_email.eml"

result = parse_email(file_path)

ips = extract_ips(result)

header_findings = analyze_headers(result)


print("\n--- EMAIL ANALYSIS ---")

for key, value in result.items():
    print(f"\n{key}:")
    print(value)


print("\nIPs found:")
print(ips)


print("\nHeader findings:")

for finding in header_findings:
    print(finding)