# 🔬 ResearchMind: Multi-Agent Research Assistant

Enter a topic and get a structured research report with sources, plus a critic's score and feedback.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-agents-1C3C3C)
![Gemini](https://img.shields.io/badge/LLM-Gemini-4285F4?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)

## Features

- **Search agent:** searches the web with DuckDuckGo (no search API key needed)
- **Reader agent:** opens one result page and extracts its text
- **Writer chain:** drafts a report with introduction, findings, conclusion and sources
- **Critic chain:** scores the report out of 10 and lists what to improve
- **Two interfaces:** a Streamlit dashboard with live step status, and a command line

## How it works

```mermaid
flowchart LR
    U([Topic]) --> S[Search agent]
    S --> R[Reader agent]
    R --> W[Writer chain]
    W --> C[Critic chain]
    W --> O([Report])
    C --> F([Score and feedback])
    S -.-> D[(DuckDuckGo)]
    R -.-> P[(Web page)]
```

The two **agents** decide how to call their tool. The two **chains** are single prompt-to-model steps.

## Documentation

| Page | What it covers |
|---|---|
| [Architecture](docs/architecture.md) | Components and dependencies |
| [Agent flow](docs/agent-flow.md) | One run from topic to feedback |
| [Tools](docs/tools.md) | Web search and page reading |
| [Writer and critic](docs/writer-and-critic.md) | Report structure and review format |
| [Reliability and limitations](docs/reliability-and-limitations.md) | Failure handling and known gaps |

## Tech stack

| Part | Tool |
|---|---|
| Agents and chains | LangChain |
| Model | Gemini (`gemini-3.5-flash-lite`) |
| Search | DuckDuckGo via `ddgs` |
| Scraping | `requests`, BeautifulSoup |
| Interface | Streamlit |

## Quick start

```bash
git clone https://github.com/anil-67140/nlp-multiagent-research-system.git
cd nlp-multiagent-research-system

python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env           # then add your GOOGLE_API_KEY
```

Get a key from [Google AI Studio](https://aistudio.google.com/app/apikey).

```bash
streamlit run app.py           # dashboard
python pipeline.py             # command line
```

## Project structure

```
├── app.py              # Streamlit dashboard
├── pipeline.py         # Command-line pipeline
├── agents.py           # Model, agents and chains
├── tools.py            # web_search and scrape_url
├── .streamlit/         # Theme settings
├── docs/
├── .env.example
└── requirements.txt
```

## Troubleshooting

| Problem | What to do |
|---|---|
| Search returns nothing or is rate limited | Wait a few seconds and retry |
| Gemini error 429 | You reached your quota; wait and retry |
| Gemini error 404 on the model | Check that the model name in `agents.py` is available to your key |
| `ModuleNotFoundError` | Activate the virtual environment and reinstall |
