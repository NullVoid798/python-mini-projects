tasks = []

choice = "0"

while choice != "3":
    choice = input("        ==TO-DO list==      \n 1. Add task \n 2.Show tasks \n 3.Exit \n 4. to delete task")

    if choice == "1":
        task = input("Enter your task? ")
        tasks.append(task)
        print("Your task is added, ")


    elif choice == "2":
        for index, task in enumerate(tasks, start=1):
           print(f" {index}, {task}")

    elif choice == "3":
        print("Thanks for using my to do list")


    elif choice == "4":
        cho = input("are you sure you wana delete the task?? \n if yes, write 8 \n if not write 7")

        if not tasks:
            print("First add a task then you can delete it")

        else:
            
            if cho == "8":
                for index, task in enumerate(tasks, start=1):
                    print(f" {index}, {task}")
                no = int(input("which task do you wana delete, "))
                tasks.pop(no - 1)
                print("your task is  deleted")

            elif cho =="7":
                print("Thanks for using my to do list")

    else:
        print("You can only choose 1,2,3 or 4, please try again")