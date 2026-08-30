from app.analyzers.spf_analyzer import get_spf_record


domain = "google.com"

result = get_spf_record(domain)

print("\n--- SPF ANALYSIS ---")
print(result)