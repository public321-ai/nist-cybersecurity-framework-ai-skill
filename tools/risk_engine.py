"""
NIST CSF 2.0 Risk Engine
Risk = Likelihood × Impact
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Optional


class RiskLevel(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


@dataclass
class Risk:
    risk_id: str
    description: str
    likelihood: int  # 1-5
    impact: int      # 1-5
    owner: str
    csf_function: Optional[str] = None
    csf_category: Optional[str] = None
    mitigation_status: str = "Open"
    target_date: Optional[str] = None

    @property
    def score(self) -> int:
        return self.likelihood * self.impact

    @property
    def level(self) -> RiskLevel:
        s = self.score
        if s <= 5:
            return RiskLevel.LOW
        elif s <= 12:
            return RiskLevel.MEDIUM
        elif s <= 19:
            return RiskLevel.HIGH
        else:
            return RiskLevel.CRITICAL

    def to_dict(self):
        return {
            "risk_id": self.risk_id,
            "description": self.description,
            "csf_function": self.csf_function,
            "csf_category": self.csf_category,
            "likelihood": self.likelihood,
            "impact": self.impact,
            "risk_score": self.score,
            "risk_level": self.level.value,
            "owner": self.owner,
            "mitigation_status": self.mitigation_status,
            "target_date": self.target_date,
        }


class RiskEngine:
    def __init__(self):
        self.risks: List[Risk] = []

    def add_risk(self, risk: Risk) -> Risk:
        self.risks.append(risk)
        return risk

    def get_risks_by_level(self, level: RiskLevel) -> List[Risk]:
        return [r for r in self.risks if r.level == level]

    def get_prioritized_risks(self) -> List[Risk]:
        return sorted(self.risks, key=lambda r: r.score, reverse=True)

    def generate_register(self) -> dict:
        return {
            "version": "1.0.0",
            "total_risks": len(self.risks),
            "critical": len(self.get_risks_by_level(RiskLevel.CRITICAL)),
            "high": len(self.get_risks_by_level(RiskLevel.HIGH)),
            "medium": len(self.get_risks_by_level(RiskLevel.MEDIUM)),
            "low": len(self.get_risks_by_level(RiskLevel.LOW)),
            "risks": [r.to_dict() for r in self.get_prioritized_risks()],
        }


# Example usage
if __name__ == "__main__":
    engine = RiskEngine()
    engine.add_risk(Risk("R001", "No MFA on admin accounts", 4, 5, "Security Team", "PROTECT", "PR.1"))
    engine.add_risk(Risk("R002", "Unpatched web server", 3, 4, "IT Team", "PROTECT", "PR.4"))
    engine.add_risk(Risk("R003", "Missing log monitoring", 3, 3, "SOC Team", "DETECT", "DE.1"))
    print(engine.generate_register())
