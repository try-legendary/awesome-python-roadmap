"""Short prediction quiz. Run with Python 3.11 or later."""

QUESTIONS = [
    ("1.4", "What does [] is [] return?", "False", "Each literal creates a new list."),
    ("2.2", "What is -7 // 3?", "-3", "Floor division rounds toward negative infinity."),
    ("3.2", "How many values are in range(2, 11, 2)?", "5", "The values are 2, 4, 6, 8 and 10."),
    ("4.6", "a = [[0]]; b = a.copy(); b[0][0] = 9. What is a[0][0]?", "9", "The inner list is shared."),
    ("5.4", "Are default arguments evaluated on every call? (yes/no)", "no", "Defaults are evaluated when the definition runs."),
    ("7.3", "How many bytes are in 'ঢ'.encode('utf-8')?", "3", "This character takes three UTF-8 bytes."),
    ("9.1", "Is a list stored on a class shared by default? (yes/no)", "yes", "Instances can see the same class attribute."),
    ("11.1", "Which exception signals iterator exhaustion?", "StopIteration", "A for loop handles this automatically."),
    ("12.1", "Which keyword rebinds an enclosing function's name?", "nonlocal", "global would target the module scope."),
    ("14.1", "Average set lookup with good hashes: O(1) or O(n)?", "O(1)", "Hashing usually avoids scanning the collection."),
    ("16.3", "Which SQL command undoes an uncommitted transaction?", "ROLLBACK", "COMMIT would persist it."),
    ("20.4", "Do [9, 10) and [10, 11) clash? (yes/no)", "no", "The first meeting excludes its end time."),
]


def main():
    score = 0
    for topic, question, answer, reason in QUESTIONS:
        guess = input(f"\n{topic}  {question} ").strip()
        if guess.casefold() == answer.casefold():
            score += 1
            print("Correct!", reason)
        else:
            print(f"Answer: {answer}. {reason}")
    print(f"\nScore: {score}/{len(QUESTIONS)}")


if __name__ == "__main__":
    main()
