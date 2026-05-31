# Incident Report — INC-001

**Incident ID:** INC-001
**Title:** Suspicious Admin Account Activity
**Severity:** P2 High
**Status:** Contained
**Detection Time:** 2024-06-01 14:30 UTC
**Resolution Time:** 2024-06-01 16:45 UTC
**CSF Function:** RESPOND
**Owner:** SOC Team

---

## Description

SIEM alert triggered for multiple failed login attempts followed by successful login from unusual geolocation on admin account `admin_svc`.

## Impact

- 1 privileged account compromised
- No data exfiltration detected
- No lateral movement observed

## Root Cause

Compromised credentials from previous phishing campaign.

## Actions Taken

1. Disabled `admin_svc` account
2. Reset all admin credentials
3. Preserved logs for forensic analysis
4. Enforced MFA on all admin accounts
5. Initiated user awareness campaign

## Lessons Learned

- MFA was not enforced on service accounts
- Geo-blocking was not configured
- Detection rule needed tuning for impossible travel

## Recommendations

- Enforce MFA on all accounts (human + service)
- Implement geo-blocking for admin access
- Tune SIEM rules for impossible travel detection
