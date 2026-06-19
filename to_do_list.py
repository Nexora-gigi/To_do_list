import json

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

print("To do list")
print("you can perform the following operations:")
print("1. Add a task")
print("2. View tasks")
print("3. Remove a task")
print("4. Clear tasks")
print("5. Mark task as completed")
print("6. Exit")

try:
    with open("tasks.json", "r") as file:
        tasks = json.load(file)

except:
    tasks = []
while True:

    choice = int(input("what do you want to do? (1, 2, 3, 4, 5, 6) "))

    if choice == 1:
        print("Type 'done' when you've added all the tasks you want to do")
        while True:
            name = input("add task: ")
            if name == "done":
                break
            due_date = input("add due date: ")
            new_task = {"name": name, "due_date": due_date, "completed": False}
            tasks.append(new_task)
            save_tasks()

    elif choice == 2:
        for index, item in enumerate(tasks, start=1):

            if item["completed"]:
                status = "Completed"
            else:
                status = "Not Completed"

            print(f"{index}. {item['name']}")
            print(f"Due date: {item['due_date']}")
            print(f"Status: {status}")
            print()

    elif choice == 3:
        if not tasks:
            print("No tasks available to remove.")
            continue

        for index, item in enumerate(tasks, start=1):
            print(f"{index}. {item['name']}")

        try:
            remove_task = int(input("Enter the number of the task to remove: "))
            tasks.pop(remove_task - 1)
            save_tasks()
            print("Task removed successfully.")
        except (ValueError, IndexError):
            print("Invalid task number.")

    elif choice == 4:
        ask = input("do you want to clear the tasks? (y/n) ")
        if ask == "y":
            tasks.clear()
            save_tasks()

            print("You have successfully removed all the tasks")
        else:
            print("delete terminated")

    elif choice == 5:
        if not tasks:
            print("No tasks available to complete.")
            continue

        for index, item in enumerate(tasks, start=1):
            print(f"{index}. {item['name']}")

        try:
            complete_task = int(input("Which task is completed? "))
            tasks[complete_task - 1]["completed"] = True
            save_tasks()
            print("Task marked as completed ✅")
        except (ValueError, IndexError):
            print("Invalid task number.")

    elif choice == 6:
        break

    else:
        print("Invalid choice, please select 1 - 6")