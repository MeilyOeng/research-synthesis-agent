import anthropic
from app.core.config import settings


client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)

async def generate(prompt: str, system: str, mock_response: str = "") -> str:
    if settings.llm_provider == "mock":
        return mock_response
    else:
        return await complete(prompt, system)


async def complete(prompt: str, system: str) -> str:
    response = await client.messages.create(
        model=settings.model_name,
        max_tokens=settings.max_tokens,
        system=system,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text
