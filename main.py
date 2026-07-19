from questions import quiz_questions
print("\nPrevious Scores:")

try:
    with open("score.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("No previous scores found.")

print("=" * 40)
print("Welcome to Quiz Time")
print("=" * 40)

name = input("Enter your name: ")
print(f"Hello {name}, let's start the quiz!")

score = 0

for question in quiz_questions:
    print("\n" + question["Question"])

    for option in question["Options"]:
        print(option)

    answer = input("Enter your answer (A/B/C/D): ").upper()

    if answer == question["Answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
with open("score.txt", "a") as file:
    file.write(f"{name} - {score}/{len(quiz_questions)}\n")

print("\nQuiz Finished!")
print(f"{name}, your score is {score}/{len(quiz_questions)}")
