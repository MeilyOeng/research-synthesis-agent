import asyncio
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from app.agents.planner import create_plan

def main() -> None:
    query = "How to predict drug-induced cardiac electrophysiological effects from ecg signals"

    plan = asyncio.run(create_plan(query))

    print(plan.model_dump_json(indent=2))


if __name__ == "__main__":
    main()