from app.core.schemas import ResearchPlan, Subtask
from dotenv import load_dotenv
import os
from app.llm.provider import generate
import json
from app.core.config import settings



PLANNER_SYSTEM_PROMPT = """You are a research planning assistant.

Your job is to break down a user's research query into 3-5 focused subtasks, each with a few search keywords.

Respond with ONLY a JSON object in exactly this shape, and nothing else — no greeting, no explanation, no markdown code fences:

{
  "subtasks": [
    {
      "text": "A clear, specific research subtask",
      "keywords": ["search keyword one", "search keyword two"]
    }
  ]
}

Rules:
- Produce between 3 and 5 subtasks.
- Each subtask must have 2-3 keywords suitable for searching academic papers or the web.
- If the user mentions uploaded documents, include at least one subtask specifically about extracting information from those documents, 
  with keywords related to the document's likely topic.
- Output must be valid JSON. Do not include any text before or after the JSON object.
"""

PROVIDER = settings.llm_provider
MOCK_PLANNER_RESPONSE = """
{
  "subtasks": [
    {
      "text": "Define catastrophic forgetting and explain why it occurs in neural networks",
      "keywords": ["catastrophic forgetting", "neural network stability plasticity dilemma"]
    },
    {
      "text": "Survey regularization-based approaches such as EWC and synaptic intelligence",
      "keywords": ["elastic weight consolidation", "synaptic intelligence continual learning"]
    },
    {
      "text": "Survey replay-based approaches to continual learning",
      "keywords": ["experience replay continual learning", "generative replay neural networks"]
    },
    {
      "text": "Identify open problems and recent benchmarks in continual learning research",
      "keywords": ["continual learning benchmarks", "catastrophic forgetting open problems"]
    }
  ]
}
"""

async def create_plan(query: str, doc_titles: list[str] = []) -> ResearchPlan:

    if doc_titles is None:
        doc_titles = []

    prompt = f"Query: {query}"
    if doc_titles:
        prompt += f"\nUploaded documents available: {', '.join(doc_titles)}"

    raw = await generate(
        prompt=prompt, 
        system=PLANNER_SYSTEM_PROMPT,
        mock_response=MOCK_PLANNER_RESPONSE)
    
    data = json.loads(raw)
    research_plan = ResearchPlan(**data)

    return research_plan
