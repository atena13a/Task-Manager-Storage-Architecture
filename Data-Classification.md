# Data Classification

## 1. Primary Data

These data are stored permanently in SQLite.

- User ID
- Username
- Password Hash
- Task ID
- Task Title
- Task Description
- Creation Date

## 2. Cache Data

These data are stored temporarily in Redis.

- Frequently accessed task lists
- Recently viewed tasks
- Temporary session information

Cache data can expire and be recreated when needed.

## 3. Changeable Data

These data may change frequently during application usage.

- Task Status (Pending, In Progress, Completed)
- Task Priority
- Due Date
- Task Description

Changes are saved in the primary database.

## 4. Summary

SQLite stores permanent data.
Redis stores temporary cached data.
Frequently changing task information is updated in SQLite.
