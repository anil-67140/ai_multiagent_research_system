# Agent flow

[← Back to README](../README.md)

```mermaid
sequenceDiagram
    actor U as User
    participant O as Orchestrator
    participant S as Search agent
    participant R as Reader agent
    participant W as Writer
    participant C as Critic

    U->>O: Topic
    O->>S: Find information
    S->>S: Call web_search
    S-->>O: URLs and summary
    O->>R: Search output
    R->>R: Scrape first URL
    R-->>O: Page content
    O->>W: Topic, search output, page content
    W-->>O: Report
    O->>C: Report
    C-->>O: Score and feedback
    O-->>U: Report and feedback
```

The orchestrator is plain Python (`app.py` or `pipeline.py`). Each step receives the previous step's text. The flow is linear: the critic's feedback is shown to you but does not change the report.
