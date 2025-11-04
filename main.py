#---------------- To-DO List --------------

def taskBox():
    tasks = []
    
    while True:
        print("======= To Do List ========")
        print("1. Add Your Task")
        print("2. Show Tasks")
        print("3. Mark as Done")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("\nEnter Your Choice- ")
        
        if not choice.isdigit() or int(choice) not in range(1, 6):
            print("😝😝😝 Invalid input! Enter no. between 1 and 5")
            continue
        
        
        if choice == '1':
            try:
                no_of_task = int(input("\nHow many task you want to add: "))
                if no_of_task <= 0:
                    print("Please enter a positive number.")
                    continue 
            except ValueError:
                print("❌ Invalid input! Enter a valid number.")
                continue
            
            for i in range(no_of_task):
                while True:
                    task = input(f"Enter Task {i + 1}: ")
                    if task.isdigit():
                        print("😝 Task cannot be a number. Please enter text.")
                        continue
                    else:
                        tasks.append({"Task":task, "Done":False})
                        print("👍 Task Added Successfully!")
                        break
        
        elif choice == '2':
            print("\nTasks:")
            for index, task in enumerate(tasks):
                status = "Done" if task["Done"] else "Not Done"
                print(f"{index + 1}. {task['Task']} - {status}")
                
        elif choice == '3':
            while True:
                try:
                    taskIndex = int(input("Enter the task no. to mark as done: ")) -1 
                    if 0 <= taskIndex < len(tasks):
                        tasks[taskIndex]["Done"] = True
                        print("Task marked a done👍")
                        break
                        
                    else:
                        print("❌ Task number is invalid.")
                        
                except ValueError:
                    print("❌ Invalid input! Enter a valid number")
                    
        elif choice == '4':
            if not tasks:
                print("No task to delete")
                continue
            
            while True:   
                try:
                    taskIndex = int(input("Enter the task number to delete: ")) - 1
                    if 0 <= taskIndex < len(tasks):
                        deleted_task = tasks.pop(taskIndex)
                        print(f"Deleted task: '{deleted_task['Task']}'")
                        break
                    else:
                        print("❌ Invalid task number.")
                        
                except ValueError:
                    print("❌ Invalid input! Enter a valid number.")
                
        elif choice == '5':
            print("Exiting the task. Goodbye 🥲🥲🥲")
            break
            
        else:
            print("❌ invalid choice. Try again.")
            
            
if __name__ == "__main__":
    taskBox()
