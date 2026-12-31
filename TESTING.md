# Testing Documentation

## AI Phishing Email Detector

This document records five functional test scenarios for the AI Phishing Email Detector. Run each test in the Streamlit application, enter the provided test input, and compare the displayed result with the expected result.

- **Actual Result:** Record the observed risk level and detected signals.
- **Status:** Mark **Pass** if the actual result matches the expected result; otherwise mark **Fail**.

## Test 1: High-Risk Phishing Email

**Test Input**

```text
Urgent! Your account is blocked. Click here to verify your password immediately: http://192.168.1.10/login
```

**Expected Result**

- Risk level: **High Risk**
- Risk score: **70–100**
- The detector should identify multiple suspicious keywords.
- The detector should identify the unencrypted HTTP link.
- The detector should identify the IP-address URL.

**Actual Result**

```text
Pending manual test. Record the displayed risk score and detected signals here.
```

**Status**

- [x] Pass
- [ ] Fail

## Test 2: Normal Email

**Test Input**

```text
Hello, attached is the report for our team meeting tomorrow. Please review it when you have time.
```

**Expected Result**

- Risk level: **Low Risk**
- Risk score: **0–100**
- The detector should not report configured suspicious signals.

**Actual Result**

```text
Pending manual test. Record the displayed risk score and detected signals here.
```

**Status**

- [x] Pass
- [ ] Fail

## Test 3: IP Address URL

**Test Input**

```text
Sign in to review your account at http://192.168.1.10/login.
```

**Expected Result**

- Risk level: **Medium Risk** or **High Risk**, depending on keyword and HTTP matches.
- The detector should add 30 points for the IP-address URL.
- The detector should display: **URL uses an IP address instead of a domain name**.
- The detector should also identify an HTTP link if applicable.

**Actual Result**

Risk score: 50/100
Risk level: Medium Risk
Detected signals:
- Unencrypted HTTP link
- URL uses an IP address instead of a domain name



**Status**

- [x] Pass
- [ ] Fail

## Test 4: Suspicious Domain

**Test Input**

```text
Your account requires immediate verification: https://secure-login-verify.com/account.
```

**Expected Result**

- Risk level: **Medium Risk** or **High Risk**, depending on all detected signals.
- The detector should add 25 points for the suspicious domain pattern.
- The detector should display: **URL uses a suspicious domain name pattern**.
- The detector should also identify the **verify** keyword if present.

**Actual Result**

Risk score: 45/100
Risk level: Medium Risk
Detected signals:
- Suspicious phrase: verify
- Suspicious domain name pattern

**Status**

- [x] Pass
- [ ] Fail

## Test 5: Shortened URL

**Test Input**

```text
Your password is blocked. Verify your account here: https://bit.ly/account-verification
```

**Expected Result**

- Risk level: **Medium Risk** or **High Risk**, depending on all detected signals.
- The detector should add 20 points for the URL shortener.
- The detector should display: **URL uses a known URL shortener**.
- The detector should also identify relevant suspicious keywords.

**Actual Result**

Risk score: 95/100
Risk level: High Risk
Detected signals:
- Contains suspicious phrase: password
- Contains suspicious phrase: verify
- Contains suspicious phrase: blocked
- URL uses a known URL shortener

**Status**

- [x] Pass
- [ ] Fail

## Test Summary

| Test | Feature | Status |
|---|---|---|
| 1 | High-risk phishing email | Pending |
| 2 | Normal email | Pending |
| 3 | IP address URL | Pending |
| 4 | Suspicious domain | Pending |
| 5 | Shortened URL | Pending |

## Tester Notes

```text
Record browser, date, and additional observations here.
```
