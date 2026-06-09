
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

sissors = ''' 
    _______
---'   ____)____
          ______)
        __________)
      (____)
---.__(___)
''' 

game_images = [rock, paper, sissors] 

user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n"))
if user_choice <= 2 or user_choice >= 0:
    print(game_images[user_choice])

computer_choice = random.randint(0, 2)
print("Computer chose:")
print(game_images[computer_choice])

# if user_choice == 0:
#     print(rock)
# elif user_choice == 1:
#     print(paper)
# elif user_choice == 2:
#     print(sissors)

# print("Computer chose:")

# if computer_choice == 0:
#     print(rock)
# elif computer_choice == 1:
#     print(paper)
# elif computer_choice == 2:
#     print(sissors)

if user_choice >= 3 or user_choice < 0:
    print("Invalid number, you lose")
elif user_choice == computer_choice:
    print("It's a draw")
elif user_choice == 0 and computer_choice == 2:
    print("You win")
elif user_choice == 1 and computer_choice == 0:
    print("You win")
elif user_choice == 2 and computer_choice == 1:
    print("You win")
elif user_choice > 2 or user_choice < 0:
    print("Invalid number, you lose")
else:
    print("You lose")