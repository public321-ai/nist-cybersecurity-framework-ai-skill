"""
NIST CSF 2.0 Maturity Assessor
Automated maturity assessment based on evidence
"""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class Evidence:
    category: str
    exists: bool
    documented: bool
    tested: bool
    automated: bool
    optimized: bool


class MaturityAssessor:
    def assess(self, evidence: Evidence) -> int:
        if not evidence.exists:
            return 0
        if not evidence.documented:
            return 1
        if not evidence.tested:
            return 2
        if not evidence.automated:
            return 3
        if not evidence.optimized:
            return 4
        return 5

    def batch_assess(self, evidences: List[Evidence]) -> Dict[str, int]:
        return {e.category: self.assess(e) for e in evidences}

    def generate_profile(self, assessments: Dict[str, int]) -> dict:
        functions = {
            "GOVERN": ["GV.1", "GV.2", "GV.3", "GV.4", "GV.5"],
            "IDENTIFY": ["ID.1", "ID.2", "ID.3", "ID.4"],
            "PROTECT": ["PR.1", "PR.2", "PR.3", "PR.4", "PR.5"],
            "DETECT": ["DE.1", "DE.2", "DE.3", "DE.4"],
            "RESPOND": ["RS.1", "RS.2", "RS.3", "RS.4", "RS.5"],
            "RECOVER": ["RC.1", "RC.2", "RC.3", "RC.4"],
        }
        profile = {"functions": {}}
        for func, cats in functions.items():
            scores = [assessments.get(c, 0) for c in cats]
            profile["functions"][func] = {
                "categories": {c: assessments.get(c, 0) for c in cats},
                "average": round(sum(scores) / len(scores), 2) if scores else 0,
            }
        all_scores = list(assessments.values())
        profile["overall"] = round(sum(all_scores) / len(all_scores), 2) if all_scores else 0
        return profile


# Example usage
if __name__ == "__main__":
    assessor = MaturityAssessor()
    evidences = [
        Evidence("PR.1", True, True, True, True, False),   # 4
        Evidence("PR.4", True, True, True, False, False),  # 3
        Evidence("DE.1", True, False, False, False, False), # 1
    ]
    assessments = assessor.batch_assess(evidences)
    print(assessor.generate_profile(assessments))
