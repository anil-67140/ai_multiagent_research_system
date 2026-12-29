# Architecture

[← Back to README](../README.md)

```mermaid
flowchart TB
    subgraph UI["Interfaces"]
        A[app.py<br/>Streamlit]
        P[pipeline.py<br/>command line]
    end
    subgraph Core["agents.py"]
        SA[Search agent]
        RA[Reader agent]
        WC[Writer chain]
        CC[Critic chain]
    end
    subgraph Tools["tools.py"]
        WS[web_search]
        SU[scrape_url]
    end
    A --> Core
    P --> Core
    SA --> WS
    RA --> SU
    WS --> DDG[(DuckDuckGo)]
    SU --> WEB[(Web page)]
    Core --> LLM[(Gemini API)]
```

All four steps share one model, set in `agents.py` with temperature 0. Both interfaces run the steps in the same order.
