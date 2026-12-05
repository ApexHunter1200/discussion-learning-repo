import random


print("Random number guessing game")

target=random.randint(1,100)

i=1
while i<= 10:
    user_guess=int(input("Guess the number from 1 to 100(inclusive):"))
    if user_guess==target:
        print("CORRECT")
        break

    elif user_guess < target:
        print("LOW")

    elif user_guess > target:
        print("HIGH")


    