# System context

```mermaid
flowchart TD
    C[Customer] --> W[Web application]
    A[Agency] --> W
    R[Administrator] --> W
    W --> API[FastAPI]
    API --> DB[(PostgreSQL)]
    API --> S[Private object storage]
    API --> G[Gemini]
    DB --> J[Worker]
    J --> DB
```
