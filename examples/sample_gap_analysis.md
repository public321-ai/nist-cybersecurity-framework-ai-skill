# Gap Analysis Report — Example Corp

**Date:** 2024-06-01
**Assessor:** NIST CSF 2.0 AI Agent
**Profile:** Current vs Target

---

## Executive Summary

| Function   | Current | Target | Gap | Priority |
|------------|---------|--------|-----|----------|
| GOVERN     | 3.2     | 4.0    | 0.8 | Medium   |
| IDENTIFY   | 2.8     | 4.0    | 1.2 | High     |
| PROTECT    | 3.0     | 4.0    | 1.0 | High     |
| DETECT     | 1.8     | 4.0    | 2.2 | Critical |
| RESPOND    | 3.2     | 4.0    | 0.8 | Medium   |
| RECOVER    | 2.8     | 4.0    | 1.2 | High     |

---

## Top 5 Gaps

| Gap ID | Category | Current | Target | Priority | Finding | Recommendation |
|--------|----------|---------|--------|----------|---------|----------------|
| G001   | DE.1     | 1       | 4      | Critical | No SIEM deployed | Deploy SIEM with 24/7 monitoring |
| G002   | PR.1     | 2       | 4      | High     | MFA not enforced | Enforce MFA for all accounts |
| G003   | ID.1     | 2       | 4      | High     | Incomplete asset inventory | Complete asset discovery |
| G004   | PR.4     | 3       | 4      | Medium   | Patching SLA 30 days | Reduce SLA to 14 days |
| G005   | RC.1     | 2       | 4      | High     | No tested DRP | Conduct annual DRP test |

---

## Remediation Roadmap

**Q3 2024:** Deploy SIEM, enforce MFA, complete asset inventory
**Q4 2024:** Reduce patching SLA, test DRP, improve detection analytics
**Q1 2025:** Optimize all functions to target maturity
