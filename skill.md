name: nist_csf_2_0_ai_agent_skill
version: 1.0.0
framework: NIST CSF 2.0 (February 2024)

description: >
  Enterprise AI agent skill system for implementing, assessing, and managing
  cybersecurity risk using NIST CSF 2.0. Supports governance, risk assessment,
  gap analysis, compliance mapping, and incident response.

capabilities:
  - governance_assessment
  - identify_assets_and_risks
  - protect_control_mapping
  - detect_monitoring_analysis
  - respond_incident_handling
  - recover_continuity_planning
  - risk_assessment
  - gap_analysis
  - maturity_scoring
  - compliance_mapping

constraints:
  - risk_based_decision_making
  - evidence_required_for_validation
  - no_compliance_guarantee
  - framework_alignment_only

functions:
  - GOVERN
  - IDENTIFY
  - PROTECT
  - DETECT
  - RESPOND
  - RECOVER

risk_formula: Likelihood × Impact
maturity_scale: 0-5

compliance_frameworks:
  - ISO 27001:2022
  - SOC 2
  - CIS Controls v8
  - GDPR
  - PCI DSS 4.0

author: NIST Cybersecurity Compliance Officer
license: MIT
