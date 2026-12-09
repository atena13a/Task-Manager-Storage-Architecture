import sqlite3

DB_NAME = "tasks.db"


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


def add_task(title, description):
    with connect() as db:
        db.execute(
            "INSERT INTO Tasks (title, description) VALUES (?, ?)",
            (title, description)
        )
    print("Task added successfully!")


def show_tasks():
    with connect() as db:
        tasks = db.execute("SELECT * FROM Tasks").fetchall()

    for task in tasks:
        print(task)


if __name__ == "__main__":
    create_tables()

    while True:
        print("\n1. Add Task")
        print("2. Show Tasks")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Task title: ")
            description = input("Description: ")
            add_task(title, description)

        elif choice == "2":
            show_tasks()

        elif choice == "3":
            break

        else:
            print("Invalid choice!")
