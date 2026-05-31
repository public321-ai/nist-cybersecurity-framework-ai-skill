"""
NIST CSF 2.0 Maturity Scoring
Scale: 0 (Not Implemented) to 5 (Optimized)
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class CategoryScore:
    category: str
    score: int  # 0-5
    evidence: str
    gaps: List[str]


class CSFScorer:
    MATURITY_LABELS = {
        0: "Not Implemented",
        1: "Ad Hoc",
        2: "Developing",
        3: "Defined",
        4: "Managed",
        5: "Optimized",
    }

    FUNCTIONS = {
        "GOVERN": ["GV.1", "GV.2", "GV.3", "GV.4", "GV.5"],
        "IDENTIFY": ["ID.1", "ID.2", "ID.3", "ID.4"],
        "PROTECT": ["PR.1", "PR.2", "PR.3", "PR.4", "PR.5"],
        "DETECT": ["DE.1", "DE.2", "DE.3", "DE.4"],
        "RESPOND": ["RS.1", "RS.2", "RS.3", "RS.4", "RS.5"],
        "RECOVER": ["RC.1", "RC.2", "RC.3", "RC.4"],
    }

    def __init__(self):
        self.scores: Dict[str, CategoryScore] = {}

    def set_score(self, category: str, score: int, evidence: str = "", gaps: List[str] = None):
        if not 0 <= score <= 5:
            raise ValueError("Score must be 0-5")
        self.scores[category] = CategoryScore(category, score, evidence, gaps or [])

    def get_function_score(self, function: str) -> float:
        categories = self.FUNCTIONS.get(function, [])
        scores = [self.scores[c].score for c in categories if c in self.scores]
        return round(sum(scores) / len(scores), 2) if scores else 0.0

    def get_overall_score(self) -> float:
        all_scores = [s.score for s in self.scores.values()]
        return round(sum(all_scores) / len(all_scores), 2) if all_scores else 0.0

    def generate_report(self) -> dict:
        report = {
            "overall_maturity": self.get_overall_score(),
            "overall_label": self.MATURITY_LABELS.get(round(self.get_overall_score()), "Unknown"),
            "functions": {},
            "categories": {},
        }
        for func, cats in self.FUNCTIONS.items():
            report["functions"][func] = {
                "score": self.get_function_score(func),
                "label": self.MATURITY_LABELS.get(round(self.get_function_score(func)), "Unknown"),
            }
        for cat, score in self.scores.items():
            report["categories"][cat] = {
                "score": score.score,
                "label": self.MATURITY_LABELS[score.score],
                "evidence": score.evidence,
                "gaps": score.gaps,
            }
        return report


# Example usage
if __name__ == "__main__":
    scorer = CSFScorer()
    scorer.set_score("PR.1", 2, "MFA on 40% of accounts", ["No MFA on service accounts", "Weak password policy"])
    scorer.set_score("PR.4", 3, "Patching within 30 days", ["Legacy systems unpatched"])
    scorer.set_score("DE.1", 1, "Basic logging only", ["No SIEM", "No real-time alerting"])
    print(scorer.generate_report())
