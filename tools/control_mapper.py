"""
NIST CSF 2.0 Control Mapper
Cross-framework control mapping engine
"""

import json
from typing import Dict, List


class ControlMapper:
    FRAMEWORKS = ["iso27001", "soc2", "cis_v8", "gdpr", "pci_dss"]

    def __init__(self, mappings_dir: str = "../mappings"):
        self.mappings: Dict[str, Dict] = {}
        for fw in self.FRAMEWORKS:
            try:
                with open(f"{mappings_dir}/csf_to_{fw}.json") as f:
                    self.mappings[fw] = json.load(f)["mappings"]
            except FileNotFoundError:
                self.mappings[fw] = {}

    def map_category(self, csf_category: str, target_framework: str) -> List[str]:
        fw = target_framework.lower().replace(" ", "_").replace(":", "")
        mapping = self.mappings.get(fw, {})
        return mapping.get(csf_category, [])

    def map_function(self, csf_function: str, target_framework: str) -> Dict[str, List[str]]:
        categories = {
            "GOVERN": ["GV.1", "GV.2", "GV.3", "GV.4", "GV.5"],
            "IDENTIFY": ["ID.1", "ID.2", "ID.3", "ID.4"],
            "PROTECT": ["PR.1", "PR.2", "PR.3", "PR.4", "PR.5"],
            "DETECT": ["DE.1", "DE.2", "DE.3", "DE.4"],
            "RESPOND": ["RS.1", "RS.2", "RS.3", "RS.4", "RS.5"],
            "RECOVER": ["RC.1", "RC.2", "RC.3", "RC.4"],
        }
        result = {}
        for cat in categories.get(csf_function, []):
            result[cat] = self.map_category(cat, target_framework)
        return result

    def coverage_analysis(self, csf_categories: List[str], target_framework: str) -> dict:
        mapped = 0
        unmapped = 0
        details = {}
        for cat in csf_categories:
            controls = self.map_category(cat, target_framework)
            if controls:
                mapped += 1
                details[cat] = controls
            else:
                unmapped += 1
                details[cat] = []
        return {
            "framework": target_framework,
            "total_categories": len(csf_categories),
            "mapped": mapped,
            "unmapped": unmapped,
            "coverage_pct": round(mapped / len(csf_categories) * 100, 1) if csf_categories else 0,
            "details": details,
        }


# Example usage
if __name__ == "__main__":
    mapper = ControlMapper()
    print(mapper.map_category("PR.1", "iso27001"))
    print(mapper.map_function("PROTECT", "soc2"))
    print(mapper.coverage_analysis(["PR.1", "PR.4", "DE.1"], "cis_v8"))
