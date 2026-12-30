#Personal Movie Watchlist
#I understood my shortcomings here's the second update

user_prompt = "Enter the movie title:"


movies = []

while True:
    i=1
    user_decision = input("Enter your preferred action (add/show/edit/exit): ")
    user_decision = user_decision.lower()
    user_decision = user_decision.strip()
    match user_decision:
        case "add":
            current_title = input(user_prompt)
            current_title = current_title.strip()
            current_title = current_title.title()
            movies.append(current_title)
        case "show" | "display":
            if movies != []:
                for index,movie in enumerate(movies):               #update: Using enumerate function instead of maintaining a counter variable to show position
                    print(f"{index+1}. {movie}")
            else :
                print("Your Watchlist is Empty")
        case "edit":
            movie_delete = int(input("Enter the title sequence to edit: "))
            movies[movie_delete-1] = input("Enter the new title: ")
        case "exit":
            print(f"Your Movie Watchlist with {len(movies)} movies is saved successfully....Bye....")
            break
        case _ :
            print("Invalid User Action......")
            print("Try Again......")


