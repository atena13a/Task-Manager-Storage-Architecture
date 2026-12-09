import sqlite3
from cache import save_cache, get_cache, delete_cache

DB_NAME = "tasks.db"
CACHE_KEY = "all_tasks"


def connect():
    return sqlite3.connect(DB_NAME)


def create_tables():
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS Tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'Pending',
                priority TEXT DEFAULT 'Medium'
            )
        """)


def clear_cache():
    try:
        delete_cache(CACHE_KEY)
    except Exception:
        print("Redis is unavailable. Cache was not cleared.")


def add_task(title, description, priority):
    with connect() as db:
        db.execute("""
            INSERT INTO Tasks (title, description, priority)
            VALUES (?, ?, ?)
        """, (title, description, priority))

    clear_cache()
    print("Task added successfully!")


def show_tasks():
    try:
        cached_tasks = get_cache(CACHE_KEY)

        if cached_tasks is not None:
            print("\nTasks loaded from Redis Cache:")
            for task in cached_tasks:
                print(task)
            return

    except Exception:
        print("Redis unavailable. Reading from SQLite.")

    with connect() as db:
        rows = db.execute("""
            SELECT * FROM Tasks
        """).fetchall()

    tasks = [
        {
            "id": row[0],
            "title": row[1],
            "description": row[2],
            "status": row[3],
            "priority": row[4]
        }
        for row in rows
    ]

    try:
        save_cache(CACHE_KEY, tasks)
    except Exception:
        print("Could not save data in Redis.")

    print("\nTasks loaded from SQLite:")
    for task in tasks:
        print(task)


def update_task(task_id, status):
    with connect() as db:
        result = db.execute("""
            UPDATE Tasks
            SET status = ?
            WHERE id = ?
        """, (status, task_id))

    if result.rowcount > 0:
        clear_cache()
        print("Task updated successfully!")
    else:
        print("Task not found.")


def delete_task(task_id):
    with connect() as db:
        result = db.execute("""
            DELETE FROM Tasks
            WHERE id = ?
        """, (task_id,))

    if result.rowcount > 0:
        clear_cache()
        print("Task deleted successfully!")
    else:
        print("Task not found.")


if __name__ == "__main__":
    create_tables()

    while True:
        print("\n===== TASK MANAGER =====")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task title: ")
            description = input("Description: ")
            priority = input("Priority (Low/Medium/High): ")
            add_task(title, description, priority)

        elif choice == "2":
            show_tasks()

        elif choice == "3":
            task_id = int(input("Task ID: "))
            status = input("New status: ")
            update_task(task_id, status)

        elif choice == "4":
            task_id = int(input("Task ID: "))
            delete_task(task_id)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")
