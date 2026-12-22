
class Task:
    def __init__(self):
        self.filename = "tasks.txt"
        self.tasks = []
        self.load_tasks()

    # Load tasks from file
    def load_tasks(self):
        try:
            with open(self.filename, "r") as file:
                self.tasks = [line.strip() for line in file if line.strip()]

        except FileNotFoundError:
            self.tasks = []

        except OSError as e:
            print("Error loading tasks:", e)

    # Save tasks into file
    def save_tasks(self):
        try:
            with open(self.filename, "w") as file:
                for task in self.tasks:
                    file.write(task + "\n")

        except OSError as e:
            print("Error saving tasks:", e)

    # Create task
    def create_task(self):
        task = input("Enter a new task: ")

        if task.strip():
            self.tasks.append(task)
            self.save_tasks()
            print("Task added successfully!")
        else:
            print("Task cannot be empty!")

    # Read tasks
    def read_task(self):
        if not self.tasks:
            print("No tasks available")

        else:
            print("\nYour Tasks:")
            for i, task in enumerate(self.tasks, start=1):
                print(i, ".", task)

    # Update task
    def update_task(self):
        self.read_task()

        if self.tasks:
            num = int(input("Enter task number to update: "))

            if 1 <= num <= len(self.tasks):
                new_task = input("Enter updated task: ")

                if new_task.strip():
                    self.tasks[num - 1] = new_task
                    self.save_tasks()
                    print("Task updated successfully!")
                else:
                    print("Task cannot be empty!")

            else:
                print("Invalid task number")

    # Delete task
    def delete_task(self):
        self.read_task()

        if self.tasks:
            num = int(input("Enter task number to delete: "))

            if 1 <= num <= len(self.tasks):
                removed = self.tasks.pop(num - 1)
                self.save_tasks()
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
        try:
            obj.update_task()
        except ValueError:
            print("Please enter a valid number!")

    elif choice == '4':
        try:
            obj.delete_task()
        except ValueError:
            print("Please enter a valid number!")

    elif choice == '5':
        print("Thank you for using Task Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
