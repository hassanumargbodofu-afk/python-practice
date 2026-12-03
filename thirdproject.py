import random
choices = ["Rock", "Paper", "Scissors"]
computer_choice = random.choice(choices) 
player_choice = input("enter your choice :")

if player_choice == "Rock" and computer_choice == "Scissors" :
    print("The player wins!")

elif player_choice == "Paper" and computer_choice == "Rock" :
    print("The player wins!")

elif  player_choice == "Scissors" and computer_choice == "Paper" :
    print("The player wins!")

elif player_choice == computer_choice :
    print("It is a tie!")

elif player_choice == "Rock" and computer_choice == "Paper" :
    print("The computer wins!")

elif player_choice == "Paper" and computer_choice == "Scissors" :
    print("The computer wins!")

elif player_choice == "Scissors" and computer_choice == "Rock" :
    print("The Computer wins!")

print(computer_choice)