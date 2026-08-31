# todo.py

FILE_NAME = "tasks.txt"


def load_tasks():
    tasks = []

    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                task = line.strip()
                if task:
                    tasks.append(task)

    except FileNotFoundError:
        pass

    return tasks


def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    if len(tasks) == 0:
        print("\nNo tasks found.")
        return

    print("\n----- YOUR TASKS -----")

    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")


def add_task(tasks):
    task = input("\nEnter your task: ").strip()

    if task == "":
        print("Task cannot be empty.")
        return

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully!")


def remove_task(tasks):
    view_tasks(tasks)

    if len(tasks) == 0:
        return

    try:
        number = int(input("\nEnter task number to remove: "))

        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)
            save_tasks(tasks)

            print(f"Task removed: {removed_task}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n========================")
        print("       TO-DO LIST")
        print("========================")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. View Tasks")
        print("4. Exit")
        print("========================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            remove_task(tasks)

        elif choice == "3":
            view_tasks(tasks)

        elif choice == "4":
            print("\nThank you for using the To-Do List!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()