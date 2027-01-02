'''The game() function in a program lets a user play a game and returns the score as an
integer. You need to read a file ‘Hi-score.txtʼ which is either blank or contains the previous
Hi-score. You need to write a program to update the Hi-score whenever the game()
function breaks the Hi-score.'''


import random

def game():
    print("You're playing the game...")

    score = random.randint(0, 100)           # 'randint' generates a random integer between 0 and 100
    # fetch the hi score
    with open("hiscore.txt", "r") as f:
        hiscore = f.read()

        if hiscore == "":
            hiscore = 0
        else:
            hiscore = int(hiscore)

    print(f"Your score is: {score}")
    if(score > hiscore):
        # write the new hiscore to the file
        print("Congratulations! You've broken the Hi-score!")
        with open("hiscore.txt", "w") as f:
            f.write(str(score))              # 'str' converts the integer to a string before writing it to the file

    return score

game()