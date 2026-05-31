# Integration Guide

## OpenAI Agents

```python
from openai import OpenAI
import yaml

with open("skill.yaml") as f:
    skill = yaml.safe_load(f)

agent = client.beta.assistants.create(
    instructions=open("prompts/csf_master_prompt.md").read(),
    tools=[{"type": "code_interpreter"}],
    model="gpt-4o"
)
```

## Claude / MCP

```python
from mcp.server import Server
from tools.risk_engine import RiskEngine

server = Server("nist-csf-agent")
server.add_tool("calculate_risk", RiskEngine().add_risk)
```

## LangChain

```python
from langchain import OpenAI, LLMChain, PromptTemplate
from langchain.agents import Tool, AgentExecutor

prompt = PromptTemplate.from_file("prompts/risk_assessment.md")
tools = [Tool("risk_engine", RiskEngine().generate_register)]
agent = AgentExecutor.from_llm_and_tools(llm, tools)
```

## CrewAI

```python
from crewai import Agent, Task, Crew

assessor = Agent(
    role="CSF Assessor",
    goal="Assess cybersecurity posture",
    backstory=open("prompts/csf_master_prompt.md").read(),
    tools=[RiskEngine, CSFScorer]
)
```
