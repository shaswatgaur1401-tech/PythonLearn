'''Project 1 : Rock Paper Scissors Game
1 for Rock
-1 for Paper
0 for Scissors
'''


import random
computer = random.choice([1, -1, 0])                   #  now computer can make random choice among them

youstr = input("Enter your choice: ").lower()
youDict = {"r": 1 , "p": -1 , "s": 0}

if youstr not in youDict:
    print("Invalid choice! Please enter r, p or s.\nThanks!!")   # Error Handling
    exit()

you = youDict[youstr]

choices = {1: "Rock", -1: "Paper", 0: "Scissors"}

print("Computer chose:", choices[computer])
print("You chose:", choices[you])                      # it shows the choices of both players

if (computer == you):
    print("It's a Draw!")

else:
    if (computer == -1 and you == 1):
      print("You Lose!")

    elif (computer == -1 and you == 0):
      print("You Win!")

    elif (computer == 1 and you == -1):
      print("You Win!")

    elif (computer == 1 and you == 0):
      print("You Lose!")

    elif (computer == 0 and you == -1):
      print("You Lose!")

    elif (computer == 0 and you == 1):
      print("You Win!")

    else:
      print("Something went wrong!")


'''if computer == you:                      # you can also use this logic instead os upper if else code
    print("Draw")

elif (computer == 1 and you == -1) or (computer == -1 and you == 0) or (computer == 0 and you == 1):
    print("You Win!")

else:
    print("Computer Wins!")'''    