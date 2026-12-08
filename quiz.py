# Multiple-Choice Quiz System

CORRECT_MARKS = 4
WRONG_MARKS = 1   # negative marking; set to 0 to turn it off

# (question, [four options], correct option)
QUESTIONS = [
    ("What is the capital of India?",
     ["Mumbai", "New Delhi", "Kolkata", "Chennai"], "B"),
    ("Which keyword defines a function in Python?",
     ["func", "define", "def", "function"], "C"),
    ("Which planet is known as the Red Planet?",
     ["Mars", "Venus", "Jupiter", "Saturn"], "A"),
    ("What is 12 x 8?",
     ["86", "92", "108", "96"], "D"),
    ("What does CPU stand for?",
     ["Central Process Unit", "Central Processing Unit",
      "Computer Personal Unit", "Central Processor Utility"], "B"),
]


def get_choice():
    """Ask until the participant enters A, B, C or D."""
    while True:
        choice = input("Your answer (A/B/C/D): ").strip().upper()
        if choice in ("A", "B", "C", "D"):
            return choice
        print("Invalid input. Please enter A, B, C or D.")


def result_message(percentage):
    if percentage >= 80:
        return "Excellent!"
    if percentage >= 60:
        return "Good job!"
    if percentage >= 40:
        return "You passed. Keep practising."
    return "Better luck next time."


def run_quiz():
    score = correct = wrong = 0
    responses = []

    for number, (question, options, answer) in enumerate(QUESTIONS, 1):
        print(f"\nQ{number}. {question}")
        for letter, option in zip("ABCD", options):
            print(f"  {letter}. {option}")

        choice = get_choice()
        responses.append((number, choice, answer))

        if choice == answer:
            print("Correct!")
            correct += 1
            score += CORRECT_MARKS
        else:
            print("Incorrect.")
            wrong += 1
            score -= WRONG_MARKS

        print(f"Correct answer: {answer}. {options['ABCD'.index(answer)]}")

    total = len(QUESTIONS) * CORRECT_MARKS
    percentage = max(score, 0) / total * 100

    print("\n===== RESULT =====")
    for number, choice, answer in responses:
        status = "Correct" if choice == answer else "Incorrect"
        print(f"Q{number}: your answer {choice}, correct answer {answer} - {status}")
    print(f"\nCorrect responses  : {correct}")
    print(f"Incorrect responses: {wrong}")
    print(f"Final score        : {score} / {total}")
    print(f"Percentage         : {percentage:.2f}%")
    print(result_message(percentage))


def main():
    print("===== QUIZ =====")
    print(f"Correct: +{CORRECT_MARKS} marks, Incorrect: -{WRONG_MARKS} mark")

    while True:
        run_quiz()
        if input("\nTry again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
