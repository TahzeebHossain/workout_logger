menu = ['Log Workout','Weekly Summary','Show Streak','Quit']

while True:
    print("==Welcome to the Workout Logger App==")
    for i, item in enumerate(menu,1):
        print(f"{i}.{item}")

    user_choice = int(input("Enter your choice: "))
    if user_choice == 1 or user_choice == 2 or user_choice == 3:
        print('Coming Soon')
    elif user_choice == 4:
        print('Goodbye')
        break
    else:
        print('Invalid Choice')