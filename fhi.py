import random 
playing = True
number = str(random.randint(0,20))
print("I will generate a number from 0 to 20, and you better guess it,and 1 number at a time. Follw rules")
print("the game ends when you get 1 hero🦸‍♂️")
while playing:
    guess = input("Give me your best guess!\n")
    if number == guess:
        print("Hooooooooooooooray. you won the freaking game.")
        print("The number was",number)
        break
    else:
        print("Nooooooooooooooooooooo.try again. GAME OVER")
