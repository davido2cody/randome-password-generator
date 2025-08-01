import random
import string

def generate_password(length=12, use_symbols=True):
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def save_password(password, filename="passwords.txt"):
    with open(filename, 'a') as file:
        file.write(password + '\n')
    print(f"💾 Password saved to {filename}")

# --- User Input Zone ---
try:
    length = int(input("📏 Enter password length: "))
    symbols = input("🔣 Include symbols? (yes/no): ").strip().lower() == "yes"

    new_password = generate_password(length, use_symbols=symbols)
    print("\n🔐 Your new password is:", new_password)

    save = input("💾 Save password to file? (yes/no): ").strip().lower()
    if save == "yes":
        save_password(new_password)
    else:
        print("❌ Password not saved.")

except ValueError:
    print("⚠️ Invalid input. Try again with a number for length.")
