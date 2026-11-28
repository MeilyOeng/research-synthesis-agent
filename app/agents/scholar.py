import httpx
import asyncio
from app.core.schemas import Source, SourceType
from app.core.config import settings

SEMANTIC_SCHOLAR_URL = "https://api.semanticscholar.org/graph/v1/paper/search"

async def search_keyword(keyword: str, limit: int = 5) -> dict:
    async with httpx.AsyncClient() as client:
        headers = {"x-api-key": settings.semantic_scholar_api_key} if settings.semantic_scholar_api_key else {}
        response = await client.get(
            SEMANTIC_SCHOLAR_URL,
            params={
                "query": keyword,
                "limit": limit,
                "fields": "title,authors,year,url,abstract"
            },
            headers=headers
        )
        response.raise_for_status()
        return response.json()


def paper_to_source(paper: dict) -> Source:
    return Source(
        title=paper.get("title", ""),
        authors=[author["name"] for author in paper.get("authors", []) if author.get("name")],
        url=paper.get("url", ""),
        year=paper.get("year"),
        snippet=paper.get("abstract") or "",
        source=SourceType.PAPER,
        relevance_score=0.5,
    )


async def search_papers(keywords: list[str], limit: int = 10) -> list[Source]:
    all_sources: list[Source] = []
    seen_urls: set[str] = set()
    for keyword in keywords:
        data = await search_keyword(keyword, limit=limit)
        for paper in data.get("data", []):
            source = paper_to_source(paper)
            if source.url and source.url in seen_urls:
                continue
            if source.url:
                seen_urls.add(source.url)
            all_sources.append(source)
        await asyncio.sleep(1)
    return all_sources
