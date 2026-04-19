"""
Autonomous Research Agent
Run: python main.py "Acme Corp"
"""

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from crewai import Crew, Process
from dotenv import load_dotenv

from agents import research_agent, strategy_agent
from tasks import research_task, strategy_task

load_dotenv()


def build_config() -> dict:
    return {
        "openai_api_key": os.getenv("OPENAI_API_KEY", ""),
        "use_ollama": os.getenv("USE_OLLAMA", "false").lower() == "true",
        "ollama_model": os.getenv("OLLAMA_MODEL", "llama3"),
        "ollama_url": os.getenv("OLLAMA_URL", "http://localhost:11434"),
        "model": os.getenv("MODEL", "gpt-4o-mini"),
    }


def save_result(company: str, result: str) -> Path:
    out_dir = Path("results")
    out_dir.mkdir(exist_ok=True)
    slug = company.lower().replace(" ", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = out_dir / f"{slug}_{timestamp}.txt"
    path.write_text(result)
    return path


def run(company: str, provider_context: str = "") -> str:
    config = build_config()

    researcher = research_agent(config)
    advisor = strategy_agent(config)

    crew = Crew(
        agents=[researcher, advisor],
        tasks=[
            research_task(researcher, company),
            strategy_task(advisor, company, provider_context),
        ],
        process=Process.sequential,
        verbose=True,
        cache=True,
    )

    result = str(crew.kickoff())
    path = save_result(company, result)
    print(f"\n✅ Report saved to {path}")
    return result


def main():
    parser = argparse.ArgumentParser(description="Autonomous B2B Research Agent")
    parser.add_argument("company", help="Target company name")
    parser.add_argument(
        "--context",
        default="",
        help="One-paragraph description of your company/offering (optional)",
    )
    args = parser.parse_args()
    run(args.company, args.context)


if __name__ == "__main__":
    main()
