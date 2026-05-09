# Simple Python Quiz - HARDMODE VERSION

qustions = [
    "What is the output of: print(2 + 3 * 2)?",
    "Which keyword is used to define a function in Python?",
    "What is the correct way to create a list?"
]

anserws = [
    "8",
    "def",
    "[1, 2, 3]"
]

score = 0

print("Welcome to the Python quizz!")
print("You will get 1 point for each correct answer\n")

for i in range(0, len(qustions)): #ici just un letters
    print("Q" + str(i+1) + ":", qustions[i])

    user_input = input("Your answer: ")

    if user_input == anserws[i]: #ici le errur c'est ecrit = cyntax erreur faut ecrir ==
        score = score + 1
        print("Correct!\n")
    else: #ici est ecirt elseif et je changer avec else
     print("Wrong answer :(\n")

print("Quiz finished!\n")
print(f"You got {score}/3 correct") #ici on peut pas additioner string avec un nombre je utilise formating opretatos

if score == "3":
    print("Perfect!")
elif score > 0:
    print("Good job, but you can do better!")
else:
    print("You need to study more Python :)")
