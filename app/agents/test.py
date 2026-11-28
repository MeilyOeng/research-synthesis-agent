import asyncio
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.agents.scholar import search_papers


def main() -> None:
    results = asyncio.run(search_papers(["catastrophic forgetting neural networks"]))
    for source in results:
        print(source.title, "-", source.year)


if __name__ == "__main__":
    main()
