
import random
import string

print("================================")
print("     RANDOM PASSWORD GENERATOR")
print("================================")

while True:

    # Get password length
    try:
        length = int(input("Enter password length (minimum 8): "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if length < 8:
        print("Password length must be at least 8.")
        continue

    # Character type selection
    print("\nChoose character types:")
    print("1. Uppercase letters")
    print("2. Lowercase letters")
    print("3. Numbers")
    print("4. Symbols")

    choices = input("Enter your choices (e.g. 1234): ")

    characters = ""
    selected_types = []

    if "1" in choices:
        characters += string.ascii_uppercase
        selected_types.append(string.ascii_uppercase)

    if "2" in choices:
        characters += string.ascii_lowercase
        selected_types.append(string.ascii_lowercase)

    if "3" in choices:
        characters += string.digits
        selected_types.append(string.digits)

    if "4" in choices:
        characters += string.punctuation
        selected_types.append(string.punctuation)

    # Validate character selection
    if len(selected_types) < 2:
        print("Please select at least 2 character types.")
        continue

    # Generate password
    password_list = []

    # Ensure at least one character from each selected type
    for group in selected_types:
        password_list.append(random.choice(group))

    # Fill remaining length
    for i in range(length - len(password_list)):
        password_list.append(random.choice(characters))

    # Shuffle password characters
    random.shuffle(password_list)

    password = "".join(password_list)

    # Display password
    print("\nYour Generated Password:", password)

    # Ask to generate another password
    again = input("\nGenerate another password? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using Password Generator!")
        break
