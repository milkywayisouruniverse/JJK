import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return [task.strip() for task in file.readlines()]

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def show_menu():
    print("\n====== TO-DO LIST ======")
    print("1. View tasks")
    print("2. Add task")
    print("3. Delete task")
    print("4. Exit")

def main():
    tasks = load_tasks()

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            if not tasks:
                print("\n📌 No tasks yet!")
            else:
                print("\n📝 Your tasks:")
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task}")

        elif choice == "2":
            task = input("\nEnter task to add: ")
            tasks.append(task)
            save_tasks(tasks)
            print("✔ Task added successfully!")

        elif choice == "3":
            if not tasks:
                print("\n⚠ No tasks to delete.")
            else:
                for idx, task in enumerate(tasks, 1):
                    print(f"{idx}. {task}")
                try:
                    task_num = int(input("\nEnter task number to delete: "))
                    removed = tasks.pop(task_num - 1)
                    save_tasks(tasks)
                    print(f"🗑 Task removed: {removed}")
                except:
                    print("❌ Invalid number!")

        elif choice == "4":
            print("\n👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Try again.")

if __name__ == "__main__":
    main()
