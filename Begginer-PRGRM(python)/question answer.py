questions=("How many elements are there in periodic table?: ",
           "which animal lays the largest egg?: ",
           "What is the most abundant gas in earths atmosphere?: ",
           "how many bones are there in human body?: ",
           "which planet in the solar system is the hottest?: ")

options=(("A. 116","B. 117","C. 118","D. 119","E. 120"),
         ("A. Whale","B. crocodile","C. elephant","D. Ostrich"),
         ("A. Nitrogen","B. Oxygen","C. Carbon di oxide","D. Hydrogen"),
         ("A. 206","B. 207","C. 208","D. 21"),
         ("A. Mercury","B. Venus","C. Earth","D. Uranus"))

answers= ("C","D","A","A","B")
guesses=[]
score=0
question_num=0

for question in questions:
    print("--------------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess ==answers[question_num]:
        score+=1
        print("correct!")
    else:
        print("Answer Is Incorrect!")
        print(f"Correct Answer Is {answers[question_num]}")
    question_num += 1

print("------------------------------")
print("            RESULT            ")
print("------------------------------")

print("Answers are: ",end=" ")
for answer in answers:
    print(answer,end=" ")
print()

print("guesses are: ",end=" ")
for guess in guesses:
    print(guess, end=" ")

print()
score=int(score /len(guesses) *100)
print(f"Your score is {score}%")


