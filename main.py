import random

VOCAB = [
    ("Privet", "hello"),
    ("Spasibo", "thank you"),
    ("Pozhaluysta", "please"),
    ("Da", "yes"),
    ("Net", "no"),
    ("Drug", "friend"),
    ("Kniga", "book"),
    ("Voda", "water"),
]

def run_quiz():
    words = VOCAB[:]
    random.shuffle(words)
    score = 0
    missed = []

    print("Basic Russian Vocabulary Quiz")
    print("-" * 30)

    for russian, english in words:
        answer = input(f"What does '{russian}' mean in English? ").strip().lower()
        if answer == english:
            print("Correct!\n")
            score += 1
        else:
            print(f"Not quite. Answer: {english}\n")
            missed.append((russian, english))

    print(f"Final Score: {score}/{len(words)}")
    if missed:
        print("\nWords to review:")
        for russian, english in missed:
            print(f"- {russian}: {english}")

if __name__ == "__main__":
    run_quiz()
