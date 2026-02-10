# import random

# choices = ["r", "p", "s"]
# computer_won = 0
# user_won = 0

# while True:
#     user_choice = input("enter r  p  s or exit : ")
#     print(f"user's choice: {user_choice}")
#     if user_choice == "exit":
#         break
#     computer_choice = random.choice(choices)
#     print(f"computer's choice: {computer_choice}")
#     if user_choice == "r" and computer_choice == "p":
#         print("computer is the winner")
#         computer_won += 1


# print(computer_won)
# print(user_won)


import random

print(random.randint(1,100))