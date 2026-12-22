
class Task:
    def __init__(self):
        self.tasks = []

    # Create a new task
    def create_task(self):
        task = input("Enter a new task: ")
        self.tasks.append(task)
        print("Task added successfully!")

    # Read and display tasks
    def read_task(self):
        if len(self.tasks) == 0:
            print("No tasks available")
        else:
            print("\nYour Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(i, ".", task)

    # Update an existing task
    def update_task(self):
        self.read_task()

        if len(self.tasks) > 0:
            num = int(input("Enter task number to update: "))

            if 1 <= num <= len(self.tasks):
                new_task = input("Enter updated task: ")
                self.tasks[num - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number")

    # Delete a task
    def delete_task(self):
        self.read_task()

        if len(self.tasks) > 0:
            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(self.tasks):
                removed = self.tasks.pop(num - 1)
                print("Task deleted:", removed)
            else:
                print("Invalid task number")


# Create object
obj = Task()

# Main menu
while True:

    print("\n===== TASK MANAGEMENT SYSTEM =====")
    print("1. Create Task")
    print("2. Read Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        obj.create_task()

    elif choice == '2':
        obj.read_task()

    elif choice == '3':
        obj.update_task()

    elif choice == '4':
        obj.delete_task()

    elif choice == '5':
        print("Thank you for using Task Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
