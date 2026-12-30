print("Welcome!!!!")
print("Let's Build a To-Do List")

user_prompt="Type add, show (display), edit, complete or exit To-Do List: "

todos=[]

while True:
    user_action=input(user_prompt)
    user_action=user_action.strip()

    match user_action:
        case "add":
            todo=input("Enter a To-do: ")
            todos.append(todo)
        case "show" | "display":
            for index,tasks in enumerate(todos):
                tasks=tasks.title()
                print(f"{index+1}. {tasks}")
        case "complete":
            complete_todo = int(input("Enter the number of todo to complete: "))
            todos.pop(complete_todo - 1)
        case "edit" | "change":
            number=int(input("Enter the no. of To-Do to edit: "))
            todos[number-1] = input("Enter new To-Do: ")
        case "exit":
            print(f"Your to-do list with {len(todos)} is saved successfully")      #update: Letting user know no. of todos he entered while he exit
            print("Bye Bye!")
            break
        case _:
            print("Hey, you entered an unknown command")

