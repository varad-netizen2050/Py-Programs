print("Welcome!!!!")
print("Let's Build a To-Do List")

user_prompt="Type add, show (display), edit or exit To-Do List: "

todos=[]

while True:
    user_action=input(user_prompt)
    user_action=user_action.strip()

    match user_action:
        case "add":
            todo=input("Enter a To-do: ")
            todos.append(todo)
        case "show" | "display":
            for tasks in todos:
                tasks=tasks.title()
                print(tasks)
        case "edit" | "change":
            number=int(input("Enter the no. of To-Do to edit: "))
            todos[number-1] = input("Enter new To-Do: ")
        case "exit":
            break
        case default:
            print("Hey, you entered an unknown command")

print("Bye Bye!*4")