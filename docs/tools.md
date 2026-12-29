# Tools

[← Back to README](../README.md)

## web_search

```mermaid
flowchart LR
    Q[Query] --> D[DuckDuckGo<br/>top 5 results]
    D -->|results| F[Title, URL, snippet<br/>300 characters]
    D -->|error| E[Error message]
    D -->|empty| N[No results message]
```

## scrape_url

```mermaid
flowchart LR
    U[URL] --> G[GET request<br/>8 s timeout]
    G -->|response| C[Remove script, style,<br/>nav and footer]
    C --> T[First 3,000 characters]
    G -->|error| E[Error message]
```

Both tools return errors as text, so a failed search or page does not stop the run.
