# ---------------- ONLINE EXAM SYSTEM ----------------

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python", "B. HTML", "C. C++", "D. Java"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. def", "B. func", "C. define", "D. function"],
        "answer": "A"
    },
    {
        "question": "What is the output of 2 + 3 * 2?",
        "options": ["A. 10", "B. 7", "C. 12", "D. 8"],
        "answer": "B"
    }
]

def start_exam():
    print("\n===== ONLINE EXAM SYSTEM =====")
    name = input("Enter Student Name: ")
    score = 0

    print("\nExam Started...\n")

    for i, q in enumerate(questions, start=1):
        print(f"Q{i}. {q['question']}")
        for option in q["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        if user_answer == q["answer"]:
            score += 1
        print()

    print("===== EXAM COMPLETED =====")
    print(f"Student Name: {name}")
    print(f"Total Questions: {len(questions)}")
    print(f"Correct Answers: {score}")
    print(f"Score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 50:
        print("Result: PASS ✅")
    else:
        print("Result: FAIL ❌")

# -------- MAIN --------
start_exam()
