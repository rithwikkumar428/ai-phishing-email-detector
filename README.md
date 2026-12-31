# AI Phishing Email Detector

A beginner-friendly Streamlit application that analyzes email text and highlights suspicious patterns commonly associated with phishing attempts.

## Project Overview

**AI Phishing Email Detector** examines pasted email content and calculates a risk score from 0 to 100. The application looks for suspicious keywords, insecure HTTP links, IP-address URLs, suspicious domain patterns, and URL shorteners. Based on the final score, it labels the email as Low, Medium, or High Risk.

> **Important:** This project provides rule-based risk analysis. It is not a trained machine learning model and should not replace professional email-security tools.

## Problem Statement

Phishing emails often attempt to create urgency, request passwords or account verification, and direct users to deceptive links. Identifying every suspicious message manually can be difficult, especially for people who are unfamiliar with phishing techniques.

This project demonstrates a simple, explainable approach to highlighting potentially dangerous emails and helping users decide when to verify a message carefully.

## Features

- Suspicious keyword detection
  - Password, verify, blocked, click here, urgent, and account suspended
- HTTP link detection
- IP-address URL detection
- Suspicious domain pattern detection
  - Examples include `paypa1.com` and `secure-login-verify.com`
- URL shortener detection
  - Examples include `bit.ly` and `tinyurl.com`
- De-duplicated URL analysis
- Risk score from 0 to 100
- Clear explanations for every detected signal
- Streamlit-based web interface

## Technologies Used

- **Python** – Core application logic
- **Streamlit** – Interactive web interface
- **Regex** – URL and suspicious-text pattern matching
- **Python Standard Library** – URL parsing and IP-address validation

## Risk Classification

| Risk Score | Risk Level | Meaning |
|---|---|---|
| 0–29 | Low Risk | No major phishing signals detected |
| 30–69 | Medium Risk | Exercise caution and verify the sender |
| 70–100 | High Risk | Possible phishing; do not click links or share information |

## Installation and Execution on Windows

### 1. Install Python

Install Python 3.9 or newer and make sure **Add Python to PATH** is selected during installation.

### 2. Open the Project Folder

Open the project folder in VS Code or open Windows PowerShell and run:

```powershell
cd "C:\Users\rithw\OneDrive\Desktop\AI PHISHING DETECTOR"
```

### 3. Create a Virtual Environment

```powershell
python -m venv venv
venv\Scripts\activate
```

### 4. Install Streamlit

```powershell
pip install streamlit
```

### 5. Run the Application

```powershell
streamlit run app.py
```

Streamlit will provide a local URL, usually `http://localhost:8501`. Open it in a browser.

## Example Test Cases

### Low-Risk Example

```text
Hello, attached is the report for our team meeting tomorrow.
```

This message may receive a low risk score because it contains no configured suspicious signals.

### Medium-Risk Example

```text
Please verify your account before the service is blocked.
```

This message may receive medium risk because it contains the words **verify** and **blocked**.

### High-Risk Example

```text
Urgent! Click here to verify your password: http://192.168.1.10/login
```

This message may receive high risk because it combines multiple suspicious keywords with an HTTP link that uses an IP address.

### Shortened URL Example

```text
Your account was blocked. Visit https://bit.ly/example to verify your password.
```

The detector may identify suspicious keywords, an HTTP/HTTPS link, and the URL shortener.

### Suspicious Domain Example

```text
Please log in securely at https://secure-login-verify.com/paypal/account.
```

The detector may identify the suspicious domain pattern and relevant keywords.

## Scoring Guide

The application adds points when signals are detected. For example:

- Suspicious keywords: 15–30 points each, depending on the word or phrase
- HTTP link: 20 points
- IP-address URL: 30 points
- Suspicious domain pattern: 25 points
- URL shortener: 20 points

The final score is limited to a maximum of 100 points.

## Current Limitations

- Detection uses predefined rules rather than trained machine learning.
- Legitimate emails may contain suspicious words and receive false positives.
- An email without matching keywords or patterns may receive a low score even if it is malicious.
- Domain reputation, sender authentication, attachment analysis, and email headers are not fully analyzed.
- The detector cannot confirm whether a link is currently safe or malicious.

Users should independently verify unexpected emails and links.

## Future Improvements

- Train a machine learning or natural-language-processing model
- Check domains against a trusted URL reputation API
- Analyze sender email domains and SPF/DKIM/DMARC information
- Detect deceptive Unicode and homoglyph domains
- Add attachment and header analysis
- Store analysis history with user consent
- Create unit tests for all detection rules
- Add model confidence scores and explainable AI output
- Support email file formats such as `.eml` and `.msg`

## License

This project is intended for educational and portfolio purposes.
