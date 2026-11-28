import asyncio
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.search.arxiv import search_papers


async def main() -> None:

    keywords = [
        "multidimensional data quality",
        "data quality assessment",
        "data quality dimensions",
        "data quality metrics"
    ]

    results = await search_papers(keywords, limit=5)

    print(f"Total papers found: {len(results)}\n")

    for i, source in enumerate(results, start=1):
        print(f"Paper {i}: {source.title}")
        print(f"Authors: {', '.join(source.authors)}")
        print(f"Year: {source.year}")
        print(f"URL: {source.url}")
        print(f"Abstract: {source.snippet[:200]}...")
        print("-" * 60)


if __name__ == "__main__":
    asyncio.run(main())