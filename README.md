# Task Manager - Storage Architecture

## Project Overview
This project demonstrates a storage architecture for a Task Manager application.

## Storage Technologies

- SQLite: Primary database for permanent data.
- Redis: Cache storage for temporary and frequently accessed data.
- MongoDB: Evaluated but not selected.

## Data Classification

- Primary Data: Users and Tasks.
- Cache Data: Frequently accessed task lists.
- Changeable Data: Task status, priority, and due dates.

## Project Structure

- main.py: Task Manager application.
- cache.py: Redis cache operations.
- database-schema.sql: Database structure.
- database-operations.sql: SQL operations.
- Storage-Architecture.md: Storage design.
- Data-Classification.md: Data classification.
- Database-Comparison.md: Database comparison.
- Storage-Flow.md: Data flow.
- Architecture-Diagram.md: Architecture diagram.
- Implementation-Plan.md: Implementation plan.

## Conclusion

SQLite is used for permanent structured data, while Redis
is designed for temporary cache storage.

MongoDB was evaluated but is not necessary for this project.
