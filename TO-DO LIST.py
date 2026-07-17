# To-Do List Application

tasks = []

while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task as Completed")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        if not tasks:
            print("\nNo tasks available.")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(tasks, start=1):
                status = "✓" if task["completed"] else "✗"
                print(f"{i}. {task['name']} [{status}]")

    elif choice == "2":
        task_name = input("Enter the task: ")
        tasks.append({"name": task_name, "completed": False})
        print("Task added successfully!")

    elif choice == "3":
        if not tasks:
            print("No tasks to update.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['name']}")
            index = int(input("Enter task number to update: ")) - 1

            if 0 <= index < len(tasks):
                new_name = input("Enter new task name: ")
                tasks[index]["name"] = new_name
                print("Task updated successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        if not tasks:
            print("No tasks to delete.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['name']}")
            index = int(input("Enter task number to delete: ")) - 1

            if 0 <= index < len(tasks):
                deleted = tasks.pop(index)
                print(f"Task '{deleted['name']}' deleted successfully!")
            else:
                print("Invalid task number.")

    elif choice == "5":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task['name']}")
            index = int(input("Enter task number to mark as completed: ")) - 1

            if 0 <= index < len(tasks):
                tasks[index]["completed"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

    elif choice == "6":
        print("Thank you for using the To-Do List App!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")