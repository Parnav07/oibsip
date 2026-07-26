import secrets
import string


CHARACTER_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{};:,.?/|",
}

AMBIGUOUS = set("0Ool1I")


def ask_yes_no(prompt):
    while True:
        answer = input(f"{prompt} (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please answer y or n.")


def get_length():
    while True:
        try:
            length = int(input("Password length (minimum 8): ").strip())
            if length >= 8:
                return length
            print("Length must be at least 8.")
        except ValueError:
            print("Please enter a whole number.")


def choose_sets():
    selected = []
    print("\nChoose at least two character types.")
    for name, characters in CHARACTER_SETS.items():
        if ask_yes_no(f"Include {name}?"):
            selected.append((name, characters))
    if len(selected) < 2:
        print("Select at least two character types.")
        return choose_sets()
    return selected


def generate_password(length, selected_sets, exclude_ambiguous=False):
    cleaned_sets = []
    for name, characters in selected_sets:
        if exclude_ambiguous:
            characters = "".join(ch for ch in characters if ch not in AMBIGUOUS)
        cleaned_sets.append((name, characters))

    required = [secrets.choice(characters) for _, characters in cleaned_sets]
    all_characters = "".join(characters for _, characters in cleaned_sets)
    remaining = [secrets.choice(all_characters) for _ in range(length - len(required))]
    password_chars = required + remaining
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def strength_label(length, selected_count):
    score = length + selected_count * 4
    if score >= 28:
        return "Strong"
    if score >= 18:
        return "Medium"
    return "Weak"


def main():
    history = []
    print("Random Password Generator")
    while True:
        length = get_length()
        selected_sets = choose_sets()
        exclude_ambiguous = ask_yes_no("Exclude ambiguous characters such as 0, O, l, 1?")
        password = generate_password(length, selected_sets, exclude_ambiguous)
        history.insert(0, password)
        history = history[:5]

        print(f"\nPassword: {password}")
        print(f"Strength: {strength_label(length, len(selected_sets))}")
        print("Session history:")
        for item in history:
            print(f"- {item}")

        if not ask_yes_no("\nGenerate another password?"):
            break


if __name__ == "__main__":
    main()
