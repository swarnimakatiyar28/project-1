import json
import os

FILE_NAME = "tasks.json"


# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []


# Save tasks into file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(my_tasks, file, indent=4)


# Add a new task
def add_task():
    task = input("Enter your task: ").strip()

    if task:
        my_tasks.append(task)
        save_tasks()
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


# Display all tasks
def view_tasks():
    if len(my_tasks) == 0:
        print("Your task list is empty.")
    else:
        print("\n------ YOUR TASKS ------")

        for index, task in enumerate(my_tasks, start=1):
            print(f"{index}. {task}")


# Update an existing task
def update_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_number = int(input("Enter task number to update: "))

        if 1 <= task_number <= len(my_tasks):
            new_task = input("Enter new task: ").strip()

            if new_task:
                my_tasks[task_number - 1] = new_task
                save_tasks()
                print("Task updated successfully!")
            else:
                print("Task cannot be empty.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Delete an existing task
def delete_task():
    view_tasks()

    if not my_tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: "))

        if 1 <= task_number <= len(my_tasks):
            removed_task = my_tasks.pop(task_number - 1)
            save_tasks()
            print(f"Deleted task: {removed_task}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Main program
def main():
    while True:
        print("\n========== TO-DO LIST ==========")
        print("Add Task")
        print("View Tasks")
        print("Update Task")
        print("Delete Task")
        print("Exit")
 
        choice = input("Enter your choice (1-5): ")
 
        if choice == "1":
             add_task()
 
        elif choice == "2":
             view_tasks()
 
        elif choice == "3":
             update_task()
 
        elif choice == "4":
             delete_task()
 
        elif choice == "5":
             print("Thank you for using To-Do List!")
             break
 
        else:
             print("Invalid choice. Please try again.")
 
 
 # Store tasks in memory
my_tasks = load_tasks()
 
 # Start the application

if __name__ == "_main_":
    main()