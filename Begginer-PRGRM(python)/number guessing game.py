import random
lowest_num= 1
highest_num= 100
answer=random.randint(lowest_num,highest_num)
guesses=0
is_running= True
print("---Welcome to Number Guessing Game!---")
print(f"Enter Your Guess Between {lowest_num} and {highest_num}")

while is_running:
    guess=(input("your guess: "))

    if guess.isdigit():
        guess = int(guess)
        guesses+=1

        if guess < lowest_num or guess > highest_num:
            print("Your Guess Is Out Of Range")
            print(f"Make Sure Your Guess is Between {lowest_num} and {highest_num}")
        elif guess < answer:
            print("your guess is too low :)")

        elif guess > answer:
            print("your guess is too high :)")
        else:
            print(f"Your Guess {guess} is correct")
            print(f"Number of guesses: {guesses}")
            print("------------Thank You------------")
            is_running= False
    else:
        print("invalid guess")
        print(f"Make Sure Your Guess is Between {lowest_num} and {highest_num} & Valid Numbers")
