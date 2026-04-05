import random
import string
import tkinter as tk
from tkinter import messagebox

# --- Function to generate password ---
def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Password length must be a number!")
        return
    
    use_lower = lower_var.get()
    use_upper = upper_var.get()
    use_numbers = number_var.get()
    use_symbols = symbol_var.get()
    
    if not (use_lower or use_upper or use_numbers or use_symbols):
        messagebox.showerror("Error", "Select at least one character type!")
        return

    lowercase_chars = string.ascii_lowercase if use_lower else ""
    uppercase_chars = string.ascii_uppercase if use_upper else ""
    number_chars = string.digits if use_numbers else ""
    symbol_chars = string.punctuation if use_symbols else ""
    
    all_chars = lowercase_chars + uppercase_chars + number_chars + symbol_chars
    
    while True:
        password = "".join(random.choice(all_chars) for _ in range(length))
        if use_lower and not any(c in lowercase_chars for c in password):
            continue
        if use_upper and not any(c in uppercase_chars for c in password):
            continue
        if use_numbers and not any(c in number_chars for c in password):
            continue
        if use_symbols and not any(c in symbol_chars for c in password):
            continue
        break
    
    # Password strength check
    strength = "Weak"
    if length >= 12 and use_lower and use_upper and use_numbers and use_symbols:
        strength = "Very Strong"
    elif length >= 10 and ((use_lower and use_upper) or (use_numbers and use_symbols)):
        strength = "Strong"
    elif length >= 8:
        strength = "Moderate"
    
    password_display.config(state="normal")
    password_display.delete(0, tk.END)
    password_display.insert(0, password)
    password_display.config(state="readonly")
    strength_label.config(text=f"Strength: {strength}")

# --- Function to save password ---
def save_password():
    password = password_display.get()
    if password:
        with open("passwords.txt", "a") as file:
            file.write(password + "\n")
        messagebox.showinfo("Saved", "Password saved to passwords.txt")
    else:
        messagebox.showwarning("Warning", "No password to save!")

# --- GUI setup ---
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x300")
root.resizable(False, False)

# Length input
tk.Label(root, text="Password Length:").pack(pady=5)
length_entry = tk.Entry(root)
length_entry.pack()

# Options
lower_var = tk.BooleanVar(value=True)
upper_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Lowercase", variable=lower_var).pack()
tk.Checkbutton(root, text="Include Uppercase", variable=upper_var).pack()
tk.Checkbutton(root, text="Include Numbers", variable=number_var).pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbol_var).pack()

# Generate button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

# Display password
password_display = tk.Entry(root, width=30, state="readonly", justify="center")
password_display.pack(pady=5)

# Strength label
strength_label = tk.Label(root, text="Strength: ")
strength_label.pack(pady=5)

# Save button
tk.Button(root, text="Save Password", command=save_password).pack(pady=5)

root.mainloop()
