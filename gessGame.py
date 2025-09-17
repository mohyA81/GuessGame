anser = input("Player 1: Please enter the number (1 -100): ")
anser = int(anser)

is_correct = False
try_count = 0

while try_count < 10 and is_correct == False:
    guess = int(input("Player 2: Please guess a number! "))
    if guess == anser:
        print("Player 2 won!")
        is_correct = True
    elif guess > anser:
        print("Your guess was too high!")
        try_count += 1
    else:
        print("Your guess was smaler!")
        try_count += 1

if is_correct == False:
    print("Player 2: You lost !")