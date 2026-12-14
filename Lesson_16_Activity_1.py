import random
playing = True
name = str(random.randint(1, 9))    

print("Welcome to the game! You have to guess a number between 1 and 9.Or else you you would be give to the shark to gettin eated by it")
print ("The game ends when you guess the 1 hero correctly or when you get eaten by the shark. BAD luck!")

while playing:
    guess = input("Enter your guess: ")
    if guess == name:
        print("You win the game")
        print("The number was",name)
        break

    else:
        print("Your guess isn't quite right. Try again or get eaten by an shark!")