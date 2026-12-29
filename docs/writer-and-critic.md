# Writer and critic

[← Back to README](../README.md)

```mermaid
flowchart TB
    T[Topic] --> W
    SR[Search output] --> W
    PC[Page content] --> W
    W[Writer prompt + Gemini] --> R[Report]
    R --> C[Critic prompt + Gemini]
    C --> F[Feedback]
```

| Report section | Critic output |
|---|---|
| Introduction | Score out of 10 |
| Key findings (at least 3) | Strengths |
| Conclusion | Areas to improve |
| Sources | One-line verdict |

The critic only sees the report, not the sources, so it judges writing and structure. It cannot confirm that the facts are correct.
