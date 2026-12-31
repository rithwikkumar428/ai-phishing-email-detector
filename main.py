import re
import ipaddress
from urllib.parse import urlparse


def find_urls(text):
    return re.findall(r"https?://[^\s]+", text, flags=re.IGNORECASE)


def check_url(url):
    risk = 0
    reasons = []
    parsed = urlparse(url)

    if parsed.scheme.lower() == "http":
        risk += 20
        reasons.append("uses unencrypted HTTP")

    if "@" in url:
        risk += 30
        reasons.append("contains a suspicious @ symbol")

    try:
        ipaddress.ip_address(parsed.hostname)
        risk += 30
        reasons.append("uses an IP address instead of a domain name")
    except (ValueError, TypeError):
        pass

    if len(url) > 100:
        risk += 20
        reasons.append("is unusually long")

    return risk, reasons


print("AI phishing email detector")
print()

email = input("Enter your email message: ").lower()
risk_score = 0

# Check suspicious keywords
if "password" in email:
    risk_score += 30
if "verify" in email:
    risk_score += 20
if "blocked" in email:
    risk_score += 25
if "click here" in email:
    risk_score += 25

urls = find_urls(email)
for url in urls:
    url_risk, reasons = check_url(url)
    risk_score += url_risk

    for reason in reasons:
        print(f"URL warning: {url} {reason}")

risk_score = min(risk_score, 100)

print("\n--- Email analysis ---")
print("Risk score:", risk_score, "/ 100")

if risk_score >= 50:
    print("Warning: Potential phishing email")
else:
    print("Email appears relatively safe, but verify it carefully")