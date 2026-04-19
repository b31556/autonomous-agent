from crewai import Agent, LLM
from tools import web_search, scrape_page, get_page_structure


def _llm(config: dict) -> LLM:
    if config.get("use_ollama"):
        return LLM(
            model=f"ollama/{config.get('ollama_model', 'llama3')}",
            base_url=config.get("ollama_url", "http://localhost:11434"),
        )
    return LLM(
        model=config.get("model", "gpt-4o-mini"),
        api_key=config["openai_api_key"],
    )


def research_agent(config: dict) -> Agent:
    return Agent(
        llm=_llm(config),
        role="Digital Intelligence Analyst",
        goal=(
            "Build a comprehensive digital and operational profile of a target company. "
            "Identify technology gaps, online presence quality, and decision-maker contact points."
        ),
        backstory=(
            "You are a senior analyst specialising in competitive intelligence. "
            "You methodically gather data from web searches, company websites, and public profiles, "
            "then synthesise it into actionable intelligence reports."
        ),
        tools=[web_search, scrape_page, get_page_structure],
        verbose=True,
        max_iter=8,
    )


def strategy_agent(config: dict) -> Agent:
    return Agent(
        llm=_llm(config),
        role="Strategic Partnership Advisor",
        goal=(
            "Analyse research findings to determine partnership viability. "
            "Identify the highest-impact service opportunities and produce a tailored outreach strategy."
        ),
        backstory=(
            "You are a business development strategist with a track record of identifying "
            "high-fit opportunities from raw intelligence data. "
            "You produce concise, evidence-backed recommendations and compelling outreach copy."
        ),
        tools=[],
        verbose=True,
    )
