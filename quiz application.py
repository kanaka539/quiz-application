# Simple Quiz Application

score = 0

questions = [
    {
        "question": "What is the capital of France?",
        "answer": "paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "answer": "mars"
    },
    {
        "question": "What is 5 + 7?",
        "answer": "12"
    }
]

print("Welcome to the Quiz!\n")

for q in questions:
    user_answer = input(q["question"] + " ").strip().lower()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer is {q['answer'].title()}.\n")

print("Quiz Completed!")
print(f"Your score: {score}/{len(questions)}")# Simple Quiz Application

score = 0

questions = [
    {
        "question": "What is the capital of France?",
        "answer": "paris"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "answer": "mars"
    },
    {
        "question": "What is 5 + 7?",
        "answer": "12"
    }
]

print("Welcome to the Quiz!\n")

for q in questions:
    user_answer = input(q["question"] + " ").strip().lower()

    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong! The correct answer is {q['answer'].title()}.\n")

print("Quiz Completed!")
print(f"Your score: {score}/{len(questions)}")