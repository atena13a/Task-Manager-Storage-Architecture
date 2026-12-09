# Storage Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Python Task Manager]
    B --> C{Check Cache}
    C -->|Cache Hit| D[Redis]
    C -->|Cache Miss| E[SQLite Database]
    E --> F[Users Table]
    E --> G[Tasks Table]
    E --> H[Update Redis Cache]
    H --> D
    D --> B
    B --> A
