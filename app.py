def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

# BASIC STRUCTURE CODE
def show_menu():
    print("\n--- TO DO APP ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")

tasks = load_tasks()
    
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            if not tasks:
                print("No tasks yet.")
        else:
            for i, task in enumerate(tasks):
                print(f"{i}. {task}")

        elif choice == "2":
            task = input("Enter new task: ")
            task.append(task)
            save_tasks(tasks)

        elif choice == "3":
        try:
            index = int(input("Enter task number to delete: "))  
            tasks.pop(index)
            save_tasks(tasks)  
        except:
            print("Invalid output!")

        elif choice == "4": 
            print("Goodbye!")
            break 

        else:
            print("Invalid Choice!")    