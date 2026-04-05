import random
import string

length = int(input("Enter password length:"))

use_lower = input("Include lowercase letters? (y/n): ").lower() == "y"
use_upper = input("Include uppercase letters? (y/n): ").lower() == "y"
use_numbers = input("Include numbers? (y/n): ").lower() == "y"
use_symbols = input("Include symbols? (y/n): ").lower() == "y"

if not (use_lower or use_upper or use_numbers or use_symbols):
    print("You need to select at least one character type!")
    exit()


lowercase_chars = string.ascii_lowercase if use_lower else ""
uppercase_chars = string.ascii_uppercase if use_upper else ""
number_chars = string.digits if use_numbers else ""
symbol_chars = string.punctuation if use_symbols else ""

all_chars = lowercase_chars + uppercase_chars + number_chars + symbol_chars

while True:
    password = "".join(random.choice(all_chars) for _ in range(length))
    
    # Bonus: Ensure at least one of each selected type is included
    if use_lower and not any(c in lowercase_chars for c in password):
        continue
    if use_upper and not any(c in uppercase_chars for c in password):
        continue
    if use_numbers and not any(c in number_chars for c in password):
        continue
    if use_symbols and not any(c in symbol_chars for c in password):
        continue
    break

print("\nYour password is:", password)

strength = "Weak"
if length >= 12 and use_lower and use_upper and use_numbers and use_symbols:
    strength = "Very Strong"
elif length >= 10 and ((use_lower and use_upper) or (use_numbers and use_symbols)):
    strength = "Strong"
elif length >= 8:
    strength = "Moderate"

print("Password strength:", strength)

# --- Step 5: Save password to file if user wants ---
save = input("Do you want to save this password? (y/n): ").lower() == "y"
if save:
    with open("passwords.txt", "a") as file:
        file.write(password + "\n")
    print("Saved to passwords.txt")