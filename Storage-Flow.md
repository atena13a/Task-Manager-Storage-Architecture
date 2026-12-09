# Storage Flow

## 1. Adding a Task
1. User enters task information.
2. Python receives the information.
3. SQLite stores the task permanently.
4. Redis may cache frequently accessed task data.

## 2. Reading Tasks
1. User requests the task list.
2. Application checks Redis first.
3. If data exists, it is returned from cache.
4. If data does not exist, SQLite is queried.
5. The result can be saved in Redis for future requests.

## 3. Updating Tasks
1. User changes task information.
2. SQLite is updated.
3. Related Redis cache is deleted.
4. Updated data is loaded when requested again.
