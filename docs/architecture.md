# Architecture

## Components

| Component | Purpose |
|-----------|---------|
| `skill.yaml` | Skill manifest and capabilities |
| `prompts/` | LLM prompts per CSF function |
| `mappings/` | Cross-framework control mappings |
| `schemas/` | JSON schemas for structured data |
| `tools/` | Python risk engine and analyzers |
| `examples/` | Sample outputs |
| `docs/` | Guides and workflows |

## Integration

- **OpenAI Agents:** Load prompts as system instructions
- **Claude / MCP:** Use tools as MCP functions
- **LangChain:** Chain prompts and tools as RunnableSequence
- **CrewAI:** Assign prompts to agent roles
- **AutoGen:** Register tools as agent capabilities

## Data Flow

1. Agent receives assessment request
2. Loads relevant prompt(s) from `prompts/`
3. Executes tools from `tools/` for calculations
4. Validates output against `schemas/`
5. Maps controls using `mappings/`
6. Returns structured report
