import httpx
import asyncio

from app.core.schemas import Source, SourceType
from app.core.config import settings


SEMANTIC_SCHOLAR_URL = (
    "https://api.semanticscholar.org/graph/v1/paper/search"
)


async def search_keyword(keyword: str, limit: int = 5) -> dict:

    headers = (
        {"x-api-key": settings.semantic_scholar_api_key}
        if settings.semantic_scholar_api_key
        else {}
    )

    async with httpx.AsyncClient(timeout=30.0) as client:

        for attempt in range(settings.max_retries):

            response = await client.get(
                SEMANTIC_SCHOLAR_URL,
                params={
                    "query": keyword,
                    "limit": limit,
                    "fields": "title,authors,year,url,abstract"
                },
                headers=headers
            )

            if response.status_code == 429:

                if attempt == settings.max_retries - 1:
                    response.raise_for_status()

                retry_after = response.headers.get("Retry-After")
                delay = 5 * (2 ** attempt)

                if retry_after and retry_after.isdigit():
                    delay = max(delay, int(retry_after))

                print(
                    f"Semantic Scholar rate limit exceeded. "
                    f"Retrying in {delay} seconds..."
                )

                await asyncio.sleep(delay)
                continue

            response.raise_for_status()

            return response.json()

    raise RuntimeError("Semantic Scholar search failed")


def paper_to_source(paper: dict) -> Source:

    return Source(
        title=paper.get("title", ""),
        authors=[
            author["name"]
            for author in paper.get("authors", [])
            if author.get("name")
        ],
        url=paper.get("url", ""),
        year=paper.get("year"),
        snippet=paper.get("abstract") or "",
        source=SourceType.PAPER,
        relevance_score=0.5,
    )


async def search_papers(
    keywords: list[str],
    limit: int = 10
) -> list[Source]:

    all_sources: list[Source] = []
    seen_urls: set[str] = set()

    for i, keyword in enumerate(keywords):

        if i > 0:
            await asyncio.sleep(1.5)

        data = await search_keyword(keyword, limit=limit)

        for paper in data.get("data", []):

            source = paper_to_source(paper)

            if source.url and source.url in seen_urls:
                continue

            if source.url:
                seen_urls.add(source.url)

            all_sources.append(source)

    return all_sources