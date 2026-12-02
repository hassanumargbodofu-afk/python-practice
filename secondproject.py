import random
number = random.randint(1, 50)
secret_number = number
print(secret_number)

guess = int(input("enter a number between 1 and 50 : " ))

while guess != secret_number :
    if guess > secret_number :
        print("Too high! Try a smaller number.")
    elif guess < secret_number :
        print("Too low! Try a heigher  number.")
    else :
        print("error")
    guess = int(input("enter a number between 1 and 50 : " ))
    

print("Correct! You guessed the secret number!")