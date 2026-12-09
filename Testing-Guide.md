# Testing Guide

## Test 1: Add Task
- Add a new task.
- Expected: Task is saved in SQLite.

## Test 2: Read Tasks
- Request the task list for the first time.
- Expected: Data is loaded from SQLite and cached in Redis.

## Test 3: Cache Hit
- Request the task list again.
- Expected: Data is loaded from Redis.

## Test 4: Update Task
- Change a task status.
- Expected: SQLite is updated and Redis cache is cleared.

## Test 5: Delete Task
- Delete a task.
- Expected: Task is removed from SQLite and Redis cache is cleared.
