import random
import os

# კატეგორიები და სიტყვები
categories = {
    "1": ("პროგრამირება", ["ალგორითმი", "პითონი", "ინკაფსულაცია", "დეველოპერი", "ცვლადი"]),
    "2": ("ქვეყნები", ["საქართველო", "იტალია", "იაპონია", "ბრაზილია", "ესპანეთი"]),
    "3": ("ცხოველები", ["ვეფხვი", "ლომი", "მგელი", "ძაღლი", "ლეოპარდი"])
}

# ascii ნახატები (6-დან 0 სიცოცხლემდე)
hangman_pics = [
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n     ===",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n     ===",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n     ===",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n     ===",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n     ===",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n     ===",
    "  +---+\n  |   |\n      |\n      |\n      |\n     ==="
]

def save_score(name, word, won):
    """შედეგის შენახვა ფაილში (შექმნა/ჩაწერა)."""
    status = "მოიგო" if won else "წააგო"
    try:
        with open("hangman_history.txt", "a", encoding="utf-8") as f:
            f.write(f"მოთამაშე: {name} | სიტყვა: {word} | შედეგი: {status}\n")
        print("შედეგი შენახულია.")
    except IOError:
        print("შეცდომა ფაილში ჩაწერისას!")

def show_history():
    """ისტორიის ჩვენება ფაილიდან (წაკითხვა)."""
    if not os.path.exists("hangman_history.txt"):
        print("\nისტორია ცარიელია.")
        return
    with open("hangman_history.txt", "r", encoding="utf-8") as f:
        content = f.read().strip()
    if not content:
        print("\nისტორია ცარიელია.")
        return
    print(f"\n--- ისტორია ---\n{content}")

def clear_history():
    """ისტორიის ფაილის წაშლა."""
    if not os.path.exists("hangman_history.txt"):
        print("\nწასაშლელი ისტორია არ არის.")
        return
    if input("წავშალოთ ისტორია? (კი/არა): ").strip().lower() in ("კი", "დიახ", "y", "yes"):
        os.remove("hangman_history.txt")
        print("ფაილი წაიშალა!")

def play_hangman():
    """თამაშის მთავარი ფუნქცია."""
    print("\nკატეგორიები: 1. პროგრამირება | 2. ქვეყნები | 3. ცხოველები")
    while (cat := input("აირჩიეთ (1-3): ").strip()) not in categories:
        print("აირჩიეთ 1, 2 ან 3!")

    secret_word = random.choice(categories[cat][1]).lower()
    guessed, attempts = set(), 6

    while attempts > 0:
        print(hangman_pics[attempts])
        board = [l if l in guessed else "_" for l in secret_word]
        print(f"სიტყვა: {' '.join(board)} | სიცოცხლე: {attempts}")
        if guessed:
            print(f"ნაცადი: {', '.join(sorted(guessed))}")

        if "_" not in board:
            break

        guess = input("ასო ან სიტყვა: ").strip().lower()
        if not guess.isalpha():
            print("შეიყვანეთ მხოლოდ ასოები!")
        elif len(guess) > 1:
            if guess == secret_word:
                guessed.update(secret_word)
                break
            attempts -= 1
            print("არასწორი სიტყვაა!")
        elif guess in guessed:
            print("ეს ასო უკვე სცადეთ!")
        else:
            guessed.add(guess)
            if guess not in secret_word:
                attempts -= 1
                print(f"'{guess}' არ არის სიტყვაში.")

    won = attempts > 0
    if won:
        print(f"\nგილოცავთ! სიტყვა: '{secret_word}'")
    else:
        print(f"{hangman_pics[0]}\nწააგეთ! სიტყვა იყო: '{secret_word}'")

    name = input("სახელი: ").strip().lower() or "უცნობი"
    save_score(name, secret_word, won)

# მთავარი მენიუ
if __name__ == "__main__":
    while True:
        print("\n=== hangman ===")
        print("1. თამაში | 2. ისტორია | 3. წაშლა | 4. გასვლა")
        choice = input("არჩევანი (1-4): ").strip()

        if choice == "1":
            play_hangman()
        elif choice == "2":
            show_history()
        elif choice == "3":
            clear_history()
        elif choice == "4":
            break
        else:
            print("აირჩიეთ 1-დან 4-მდე!")
