import httpx
import asyncio
import xml.etree.ElementTree as ET

from app.core.schemas import Source, SourceType


ARXIV_URL = "https://export.arxiv.org/api/query"

NAMESPACES = {
    "atom": "http://www.w3.org/2005/Atom"
}


def build_search_query(keyword: str) -> str:
    words = keyword.split()
    return " AND ".join(
        f"(ti:{word} OR abs:{word})"
        for word in words
    )


async def search_keyword(
    keyword: str,
    limit: int = 10
) -> list[Source]:

    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.get(
            ARXIV_URL,
            params={
                "search_query": build_search_query(keyword),
                "start": 0,
                "max_results": limit,
                "sortBy": "relevance",
                "sortOrder": "descending"
            }
        )

        response.raise_for_status()

    root = ET.fromstring(response.text)

    sources = []

    for entry in root.findall("atom:entry", NAMESPACES):

        title = entry.findtext(
            "atom:title", "", NAMESPACES
        )

        abstract = entry.findtext(
            "atom:summary", "", NAMESPACES
        )

        url = entry.findtext(
            "atom:id", "", NAMESPACES
        )

        published = entry.findtext(
            "atom:published", "", NAMESPACES
        )

        authors = [
            author.findtext("atom:name", "", NAMESPACES)
            for author in entry.findall("atom:author", NAMESPACES)
        ]

        source = Source(
            title=" ".join(title.split()),
            authors=authors,
            url=url,
            year=int(published[:4]) if published else None,
            snippet=" ".join(abstract.split()),
            source=SourceType.PAPER,
            relevance_score=0.5
        )

        sources.append(source)

    return sources


async def search_papers(
    keywords: list[str],
    limit: int = 10
) -> list[Source]:

    all_sources: list[Source] = []
    seen_urls: set[str] = set()

    for i, keyword in enumerate(keywords):

        if i > 0:
            await asyncio.sleep(3)

        sources = await search_keyword(keyword, limit)

        for source in sources:

            if source.url in seen_urls:
                continue

            seen_urls.add(source.url)
            all_sources.append(source)

    return all_sources
