import ipaddress
import re
from urllib.parse import urlparse

import streamlit as st


st.set_page_config(page_title="AI Phishing Detector", page_icon="🛡️")
st.title("AI Phishing Email Detector")
st.write("Analyze suspicious emails and identify phishing risks.")

email = st.text_area("Paste your email message here", height=200)

if st.button("Analyze email"):
    if not email.strip():
        st.warning("Please enter an email message.")
    else:
        message = email.lower()
        risk_score = 0
        reasons = []

        suspicious_keywords = {
            "password": 30,
            "verify": 20,
            "blocked": 25,
            "click here": 25,
            "urgent": 15,
            "account suspended": 30,
        }

        for keyword, points in suspicious_keywords.items():
            if keyword in message:
                risk_score += points
                reasons.append(f"Contains suspicious phrase: '{keyword}'")

        urls = re.findall(r"https?://[^\s]+", message)
        shorteners = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd"}

        for url in set(urls):
            if url.startswith("http://"):
                risk_score += 20
                reasons.append("Contains an unencrypted HTTP link")

            hostname = urlparse(url).hostname

            try:
                ipaddress.IPv4Address(hostname)
                risk_score += 30
                reasons.append("URL uses an IP address instead of a domain name")
            except (ipaddress.AddressValueError, TypeError):
                pass

            if hostname:
                hostname = hostname.lower()

                if hostname in shorteners or any(hostname.endswith("." + shortener) for shortener in shorteners):
                    risk_score += 20
                    reasons.append("URL uses a known URL shortener")

                suspicious_domain_patterns = (
                    r"paypa[l1]",
                    r"secure[-.]?(login|verify|account)",
                    r"(login|verify|account)[-.]?(secure|verify|update)",
                )

                if any(re.search(pattern, hostname) for pattern in suspicious_domain_patterns):
                    risk_score += 25
                    reasons.append("URL uses a suspicious domain name pattern")

        risk_score = min(risk_score, 100)

        st.subheader("Analysis Result")
        st.progress(risk_score)
        st.metric("Risk score", f"{risk_score} / 100")

        if reasons:
            st.write("Detected signals:")
            for reason in reasons:
                st.write(f"- {reason}")

        if risk_score <= 29:
            st.success("Low Risk — No major phishing signals detected")
        elif risk_score <= 69:
            st.warning("Medium Risk — Exercise caution and verify the sender")
        else:
            st.error("High Risk — Potential phishing email; do not click links or share information")
