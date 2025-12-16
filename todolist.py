import sqlite3

conn = sqlite3.connect("todo.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT,
    status TEXT
)
""")
conn.commit()


def add_tasks():
    print("\nEnter 3 tasks:")
    for i in range(3):
        task = input(f"Task {i+1}: ")
        cursor.execute(
            "INSERT INTO tasks (task, status) VALUES (?, ?)",
            (task, "pending")
        )
    conn.commit()
    print("Tasks added successfully\n")


def view_tasks():
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    print("\nID | Task | Status")
    print("-" * 30)
    for t in tasks:
        print(f"{t[0]} | {t[1]} | {t[2]}")
    print()


def mark_completed():
    task_id = input("Enter task ID to mark as completed: ")
    cursor.execute(
        "UPDATE tasks SET status = 'completed' WHERE id = ?",
        (task_id,)
    )
    conn.commit()
    print("Task marked as completed\n")


def view_pending():
    cursor.execute("SELECT * FROM tasks WHERE status = 'pending'")
    tasks = cursor.fetchall()

    print("\nPending Tasks:")
    print("ID | Task")
    print("-" * 20)
    for t in tasks:
        print(f"{t[0]} | {t[1]}")
    print()


def delete_task():
    task_id = input("Enter task ID to delete: ")
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    print("Task deleted successfully\n")


while True:
    print("""
To-Do List Menu
1. Add Tasks
2. View All Tasks
3. Mark Task as Completed
4. View Pending Tasks
5. Delete a Task
6. Exit
""")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_tasks()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        mark_completed()
    elif choice == "4":
        view_pending()
    elif choice == "5":
        delete_task()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again\n")

conn.close()
