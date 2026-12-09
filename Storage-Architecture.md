# Storage Architecture

## 1. Primary Database (SQLite)

SQLite is used to store the main and permanent data of the Task Manager.

Stored data:
- Users
- Tasks
- Task titles and descriptions
- Task status
- Priority
- Due dates

## 2. Cache Storage (Redis)

Redis is used to store temporary and frequently accessed data.

Stored data:
- Recently viewed tasks
- Frequently accessed task lists
- Temporary user sessions

Redis improves performance by reducing repeated database queries.

## 3. MongoDB Evaluation

MongoDB is a NoSQL database.

It is useful for flexible and unstructured data. However, the main data in this Task Manager has a structured format and relationships.

Therefore, SQLite is a simpler choice for the primary database.

## 4. Final Decision

- SQLite: Primary data storage
- Redis: Cache and temporary data
- MongoDB: Not required in this version

## 5. Conclusion

Using SQLite and Redis provides a simple and efficient storage architecture for this Task Manager.
