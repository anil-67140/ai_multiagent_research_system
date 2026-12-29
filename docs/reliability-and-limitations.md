# Reliability and limitations

[← Back to README](../README.md)

```mermaid
flowchart TB
    A[Run a step] --> B{Tool error?}
    B -->|Yes| C[Error text goes to the agent]
    C --> D[Run continues]
    B -->|No| D
    A --> E{Model or API error?}
    E -->|Dashboard| F[Error shown in the UI]
    E -->|Command line| G[Program stops]
```

## Limitations

- Only one page is read in depth, and only its first 3,000 characters.
- Reports can contain errors. Check the sources before relying on them.
- Pages that block scrapers or need JavaScript give little or no text.
- Web text goes into the prompts, so a malicious page could try to steer the model.
- `scrape_url` does not restrict which addresses it opens. Add checks before hosting it publicly.
- The same model writes and reviews the report.
- There are no automated tests or evaluation yet.
