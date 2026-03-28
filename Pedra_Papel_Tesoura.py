import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_imagens = [rock, paper, scissors]

Name_user = input("Enter your name: ")

while True:
    user_choice = int(input("What do you choose? type 0 for Rock, 1 for Paper, 2 for Scissors?: "))

    if user_choice >= 0 and user_choice <= 2:
        print(game_imagens[user_choice])

    computer_choice = random.randint(0,2)
    print("computer chose: ")
    print(game_imagens[computer_choice])

    computer_choice = random.randint(0,2)
    print(f"Computer chose: {computer_choice}")

    if user_choice == 0 and computer_choice == 2:
        print(f"{Name_user} wins!")
    elif computer_choice == 0 and user_choice == 2:
        print("You Lose")
    elif computer_choice > user_choice:
        print("You Lose")
    elif user_choice > computer_choice:
        print(f"{Name_user} wins!")
    elif computer_choice == user_choice:
        print("It's a draw")
    elif user_choice >=3 or user_choice <0:
        print("You typed an invalid number. You Loser!")