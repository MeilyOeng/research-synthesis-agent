from app.core.config import settings
from app.core.schemas import Source

from app.search import arxiv
from app.search import semantic_scholar


async def search_papers(
    keywords: list[str],
    limit: int = 5
) -> list[Source]:

    if settings.scholar_provider == "arxiv":
        return await arxiv.search_papers(
            keywords, limit
        )

    if settings.scholar_provider == "semantic_scholar":
        return await semantic_scholar.search_papers(
            keywords, limit
        )

    raise ValueError(
        f"Unsupported scholar provider: "
        f"{settings.scholar_provider}"
    )