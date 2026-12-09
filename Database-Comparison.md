# Database Comparison

## 1. SQL (SQLite)

Advantages:
- Structured data storage
- Supports relationships between tables
- Easy to use
- Suitable for users and tasks

Disadvantages:
- Limited for large distributed applications

## 2. Redis

Advantages:
- Very fast data access
- Stores data in memory
- Suitable for caching temporary data

Disadvantages:
- Not the best choice for permanent relational data

## 3. MongoDB

Advantages:
- Flexible document structure
- Suitable for unstructured data
- Easy to change document fields

Disadvantages:
- Not necessary for this simple Task Manager

## 4. Final Choice

SQLite is selected as the primary database because task data is structured.

Redis is selected for temporary cache data.

MongoDB is not used because the project does not require flexible document storage.
