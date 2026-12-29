this is the file to add tasks
def add_task(tasks):
    task = input("Enter a task: ")

    if task.strip():
        tasks.append({
            "task": task,
            "completed": False
        })
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")
