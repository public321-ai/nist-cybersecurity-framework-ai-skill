# NIST CSF 2.0 AI Agent Skill Pack

Enterprise-ready AI agent skills for implementing, assessing, and managing cybersecurity risk using NIST CSF 2.0 (February 2024).

## Quick Start

```bash
pip install pyyaml
python tools/risk_engine.py
python tools/csf_scoring.py
```

## Structure

- `skill.yaml` — Skill manifest
- `prompts/` — 12 LLM prompts
- `mappings/` — 5 cross-framework JSON mappings
- `schemas/` — 5 JSON schemas
- `tools/` — 6 Python tools
- `examples/` — 4 sample outputs
- `docs/` — 4 guides

## Capabilities

- Governance assessment
- Risk identification & register
- Control mapping (ISO 27001, SOC 2, CIS v8, GDPR, PCI DSS)
- Gap analysis
- Maturity scoring (0–5)
- Incident response
- Continuous monitoring

## Integration

Supports OpenAI Agents, Claude/MCP, LangChain, CrewAI, AutoGen, and custom GRC platforms.

## License

MIT
