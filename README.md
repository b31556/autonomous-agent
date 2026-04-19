# Autonomous Research Agent

A multi-agent intelligence pipeline built with [CrewAI](https://github.com/joaomdmoura/crewAI). Given a company name, it autonomously researches their digital presence, identifies operational pain points, and produces a go/no-go recommendation with a personalised outreach draft.

Supports both OpenAI models and local inference via [Ollama](https://ollama.com).

---

## How it works

```
Input: company name
        │
        ▼
┌───────────────────────────────────────────┐
│  Research Agent                           │
│                                           │
│  Tools: web_search → scrape_page          │
│         get_page_structure                │
│                                           │
│  Autonomously explores the company's      │
│  web presence, reviews, social media,     │
│  and competitor landscape.                │
└───────────────────┬───────────────────────┘
                    │ structured report
                    ▼
┌───────────────────────────────────────────┐
│  Strategy Agent                           │
│                                           │
│  Analyses the research report, scores     │
│  opportunity fit, and drafts a            │
│  personalised outreach email if viable.   │
└───────────────────┬───────────────────────┘
                    │
                    ▼
         results/<company>_<timestamp>.txt
```

Agents run sequentially — the strategy agent receives the research agent's full output as context before making its assessment. Results are saved to `results/`.

---

## Quickstart

```bash
git clone https://github.com/b31556/autonomous-agent
cd autonomous-agent
pip install -r requirements.txt
cp .env.example .env   # add your OPENAI_API_KEY
```

**Run against a company:**
```bash
python main.py "Acme Corp"
```

**With custom provider context:**
```bash
python main.py "Acme Corp" --context "We build web platforms and automation tools for SMEs."
```

**Using a local Ollama model instead of OpenAI:**
```bash
# In .env:
USE_OLLAMA=true
OLLAMA_MODEL=llama3

python main.py "Acme Corp"
```

---

## Output

The pipeline produces a two-part report saved to `results/`:

**Part 1 — Intelligence Report** (Research Agent)
- Digital maturity score (0–5)
- Web presence breakdown: SSL, CMS, mobile readiness, e-commerce
- Social media footprint and engagement signals
- Operational pain points with source evidence
- Contact intelligence
- Competitive comparison

**Part 2 — Strategy + Outreach** (Strategy Agent)
- PURSUE / PASS decision with rationale
- Top 2–3 service opportunities with ROI framing
- Personalised outreach email draft referencing specific research findings

---

## Project structure

```
autonomous-agent/
├── main.py          # Entry point and Crew orchestration
├── agents.py        # Agent definitions (Research + Strategy)
├── tasks.py         # Task definitions with structured prompts
├── tools.py         # CrewAI tools: web_search, scrape_page, get_page_structure
├── requirements.txt
└── .env.example
```

---

## Configuration

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | — | Required unless using Ollama |
| `MODEL` | `gpt-4o-mini` | OpenAI model to use |
| `USE_OLLAMA` | `false` | Use local Ollama instead of OpenAI |
| `OLLAMA_MODEL` | `llama3` | Ollama model name |
| `OLLAMA_URL` | `http://localhost:11434` | Ollama server URL |

---

## Tech stack

- **[CrewAI](https://github.com/joaomdmoura/crewAI)** — multi-agent orchestration
- **[Ollama](https://ollama.com)** — local LLM inference (optional)
- **BeautifulSoup4** — web scraping
- **googlesearch-python** — programmatic Google search
- **python-dotenv** — environment configuration
