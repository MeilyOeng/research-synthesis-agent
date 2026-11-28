from google import genai
from google.genai import types
from app.core.config import settings


async def complete(
    prompt: str,
    system: str = "",
    mock_response: str | None = None,
    json_mode: bool = False
) -> str:

    if settings.llm_provider == "mock":
        if mock_response is None:
            raise ValueError("No mock response provided")

        return mock_response

    if not settings.gemini_api_key:
        raise ValueError("Gemini API key is missing")

    client = genai.Client(api_key=settings.gemini_api_key)

    async with client.aio as async_client:
        response = await async_client.models.generate_content(
            model=settings.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system or None,
                max_output_tokens=settings.max_tokens,
                response_mime_type=(
                    "application/json" if json_mode else "text/plain"
                )
            )
        )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    return response.text