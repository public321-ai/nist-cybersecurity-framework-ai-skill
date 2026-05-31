"""
NIST CSF 2.0 Incident Classifier
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Optional


class Severity(Enum):
    P1_CRITICAL = "P1 Critical"
    P2_HIGH = "P2 High"
    P3_MEDIUM = "P3 Medium"
    P4_LOW = "P4 Low"


class IncidentType(Enum):
    UNAUTHORIZED_ACCESS = "Unauthorized Access"
    MALWARE = "Malware"
    DATA_BREACH = "Data Breach"
    DOS = "Denial of Service"
    INSIDER_THREAT = "Insider Threat"
    PHISHING = "Phishing"
    SUPPLY_CHAIN = "Supply Chain"
    OTHER = "Other"


@dataclass
class Incident:
    incident_id: str
    title: str
    incident_type: IncidentType
    severity: Severity
    description: str
    csf_function: str = "RESPOND"
    impact: Optional[str] = None
    actions: List[str] = None
    owner: str = "TBD"


class IncidentClassifier:
    SEVERITY_RULES = {
        IncidentType.DATA_BREACH: Severity.P1_CRITICAL,
        IncidentType.UNAUTHORIZED_ACCESS: Severity.P2_HIGH,
        IncidentType.MALWARE: Severity.P2_HIGH,
        IncidentType.DOS: Severity.P2_HIGH,
        IncidentType.INSIDER_THREAT: Severity.P2_HIGH,
        IncidentType.PHISHING: Severity.P3_MEDIUM,
        IncidentType.SUPPLY_CHAIN: Severity.P2_HIGH,
        IncidentType.OTHER: Severity.P3_MEDIUM,
    }

    def classify(self, incident_type: IncidentType, business_impact: str = "") -> Severity:
        base = self.SEVERITY_RULES.get(incident_type, Severity.P3_MEDIUM)
        if "critical" in business_impact.lower() or "widespread" in business_impact.lower():
            return Severity.P1_CRITICAL
        return base

    def generate_response_plan(self, incident: Incident) -> dict:
        plans = {
            IncidentType.UNAUTHORIZED_ACCESS: [
                "Disable compromised accounts",
                "Preserve logs and evidence",
                "Conduct forensic analysis",
                "Reset credentials",
                "Review access logs",
            ],
            IncidentType.MALWARE: [
                "Isolate infected systems",
                "Run antivirus/EDR scan",
                "Preserve forensic images",
                "Eradicate malware",
                "Verify system integrity",
            ],
            IncidentType.DATA_BREACH: [
                "Contain breach scope",
                "Notify legal/compliance",
                "Assess data exposure",
                "Notify affected parties per regulation",
                "Conduct root cause analysis",
            ],
            IncidentType.PHISHING: [
                "Block sender/email",
                "Reset affected credentials",
                "User awareness notification",
                "Hunt for related activity",
            ],
            IncidentType.DOS: [
                "Activate DDoS mitigation",
                "Contact ISP/CDN",
                "Scale resources",
                "Law enforcement notification if applicable",
            ],
        }
        return {
            "incident_id": incident.incident_id,
            "type": incident.incident_type.value,
            "severity": incident.severity.value,
            "response_actions": plans.get(incident.incident_type, ["Triage and investigate"]),
            "csf_function": incident.csf_function,
            "owner": incident.owner,
        }


# Example usage
if __name__ == "__main__":
    classifier = IncidentClassifier()
    incident = Incident("INC-001", "Suspicious admin login", IncidentType.UNAUTHORIZED_ACCESS, Severity.P2_HIGH, "MFA bypass attempt", owner="SOC Team")
    print(classifier.generate_response_plan(incident))
