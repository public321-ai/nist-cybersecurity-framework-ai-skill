"""
NIST CSF 2.0 Gap Analyzer
Compares Current vs Target Profile
"""

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class Gap:
    gap_id: str
    csf_function: str
    csf_category: str
    current: int
    target: int
    finding: str
    recommendation: str
    owner: str


class GapAnalyzer:
    PRIORITY_MAP = {
        1: "Low",
        2: "Low",
        3: "Medium",
        4: "High",
        5: "Critical",
    }

    def __init__(self):
        self.gaps: List[Gap] = []

    def analyze(self, current_profile: Dict[str, int], target_profile: Dict[str, int], 
                findings: Dict[str, str], recommendations: Dict[str, str], owners: Dict[str, str]) -> List[Gap]:
        gap_id = 1
        for category, target in target_profile.items():
            current = current_profile.get(category, 0)
            delta = target - current
            if delta > 0:
                self.gaps.append(Gap(
                    gap_id=f"G{gap_id:03d}",
                    csf_function=self._get_function(category),
                    csf_category=category,
                    current=current,
                    target=target,
                    finding=findings.get(category, f"{category} below target maturity"),
                    recommendation=recommendations.get(category, f"Improve {category} to level {target}"),
                    owner=owners.get(category, "TBD"),
                ))
                gap_id += 1
        return self.gaps

    def _get_function(self, category: str) -> str:
        mapping = {
            "GV": "GOVERN", "ID": "IDENTIFY", "PR": "PROTECT",
            "DE": "DETECT", "RS": "RESPOND", "RC": "RECOVER"
        }
        return mapping.get(category.split(".")[0], "UNKNOWN")

    def get_prioritized_gaps(self) -> List[Gap]:
        return sorted(self.gaps, key=lambda g: g.target - g.current, reverse=True)

    def generate_report(self) -> dict:
        return {
            "total_gaps": len(self.gaps),
            "gaps": [
                {
                    "gap_id": g.gap_id,
                    "csf_function": g.csf_function,
                    "csf_category": g.csf_category,
                    "current_maturity": g.current,
                    "target_maturity": g.target,
                    "gap": g.target - g.current,
                    "priority": self.PRIORITY_MAP.get(g.target - g.current, "Medium"),
                    "finding": g.finding,
                    "recommendation": g.recommendation,
                    "owner": g.owner,
                }
                for g in self.get_prioritized_gaps()
            ],
        }


# Example usage
if __name__ == "__main__":
    analyzer = GapAnalyzer()
    current = {"PR.1": 2, "PR.4": 3, "DE.1": 1}
    target = {"PR.1": 4, "PR.4": 4, "DE.1": 3}
    findings = {"PR.1": "MFA not fully deployed", "PR.4": "Patching SLA missed", "DE.1": "No SIEM"}
    recommendations = {"PR.1": "Enforce MFA everywhere", "PR.4": "Reduce patching SLA to 14 days", "DE.1": "Deploy SIEM"}
    owners = {"PR.1": "IAM Team", "PR.4": "Infrastructure Team", "DE.1": "SOC Team"}
    analyzer.analyze(current, target, findings, recommendations, owners)
    print(analyzer.generate_report())
