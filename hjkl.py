import random
while True:
    user = str(input("ener a choice    Rock   Paper   scissors : "))
    posible_action= ["rock","paper","scissor"]
    computer_action = random.choice(posible_action)
    print(f"\nYou Chose {user}, computer Chose{computer_action}.\n") 
    if user ==  computer_action:
        print(f"both playes selected{user}. It is a tie")
    elif user == 'rock':
        if computer_action=='scissors':
            print("Rock smashes scissos! you win")
        else:
            print("paper covers rock !You lose")
    elif user == 'paper':
        if computer_action=='rock':
            print("paper covers rock !you win")
        else:
            print("scissors cuts paper !You lose")
    elif user == 'scissors':
        if computer_action=='paper':
            print("scissors cuts paper !you win")
        else:
            print("rock smashesscissors !You lose")
    play_again=input("Play again(y/n):")         
    if play_again != 'y':
        break