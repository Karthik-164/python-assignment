# Q16 Guessing Game

import random
secret = random.randint(1,100)

for i in range(7):
    guess = int(input("Guess: "))
    if guess == secret:
        print("Correct!")
        break
    elif guess > secret:
        print("Too High")
    else:
        print("Too Low")
else:
    print("Number was:", secret)