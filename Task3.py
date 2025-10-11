# password_generator.py
# Simple Password Generator GUI using tkinter
# Run with: python password_generator.py

import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

def generate_password():
    try:
        length = int(length_var.get())
    except ValueError:
        messagebox.showerror("Error", "Length mein valid number daalo.")
        return

    if length <= 0:
        messagebox.showerror("Error", "Length 1 se chhoti nahi ho sakti.")
        return

    # build character pool based on user choices
    pool = ""
    if var_lower.get(): pool += string.ascii_lowercase
    if var_upper.get(): pool += string.ascii_uppercase
    if var_digits.get(): pool += string.digits
    if var_symbols.get(): pool += "!@#$%^&*()-_=+[]{};:,.<>/?\\|`~"

    if not pool:
        messagebox.showerror("Error", "Kam se kam ek character type select karo.")
        return

    # ensure password contains at least one of each selected type if possible
    password_chars = []

    # helper to add one guaranteed char from each selected set
    guaranteed = []
    if var_lower.get(): guaranteed.append(random.choice(string.ascii_lowercase))
    if var_upper.get(): guaranteed.append(random.choice(string.ascii_uppercase))
    if var_digits.get(): guaranteed.append(random.choice(string.digits))
    if var_symbols.get(): guaranteed.append(random.choice("!@#$%^&*()-_=+[]{};:,.<>/?\\|`~"))

    # if requested length less than number of guaranteed categories, trim guaranteed
    if length < len(guaranteed):
        # just take first length guaranteed to satisfy length constraint
        guaranteed = guaranteed[:length]

    password_chars.extend(guaranteed)

    # fill remaining chars
    while len(password_chars) < length:
        password_chars.append(random.choice(pool))

    random.shuffle(password_chars)
    pwd = "".join(password_chars)

    password_var.set(pwd)
    update_strength_label(pwd)

def copy_to_clipboard():
    pwd = password_var.get()
    if not pwd:
        messagebox.showinfo("Info", "Pehle password generate karo.")
        return
    root.clipboard_clear()
    root.clipboard_append(pwd)
    messagebox.showinfo("Copied", "Password clipboard mein copy ho gaya.")

def update_strength_label(pwd: str):
    # rudimentary strength meter
    score = 0
    if any(c.islower() for c in pwd): score += 1
    if any(c.isupper() for c in pwd): score += 1
    if any(c.isdigit() for c in pwd): score += 1
    if any(c in "!@#$%^&*()-_=+[]{};:,.<>/?\\|`~" for c in pwd): score += 1
    if len(pwd) >= 12: score += 1

    if score <= 1:
        strength = "Very Weak"
    elif score == 2:
        strength = "Weak"
    elif score == 3:
        strength = "Medium"
    elif score == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    strength_label.config(text=f"Strength: {strength}")

# --- GUI setup ---
root = tk.Tk()
root.title("Password Generator Box")
root.resizable(False, False)
root.geometry("420x300")

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

# options
length_var = tk.StringVar(value="12")
var_lower = tk.BooleanVar(value=True)
var_upper = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

ttk.Label(frame, text="Password Length:").grid(row=0, column=0, sticky="w")
length_entry = ttk.Entry(frame, textvariable=length_var, width=6)
length_entry.grid(row=0, column=1, sticky="w", padx=(6,0))

# checkbuttons
ttk.Label(frame, text="Include:").grid(row=1, column=0, sticky="nw", pady=(8,0))
checks_frame = ttk.Frame(frame)
checks_frame.grid(row=1, column=1, columnspan=2, sticky="w", pady=(8,0))

ttk.Checkbutton(checks_frame, text="Lowercase (a-z)", variable=var_lower).grid(row=0, column=0, sticky="w")
ttk.Checkbutton(checks_frame, text="Uppercase (A-Z)", variable=var_upper).grid(row=1, column=0, sticky="w")
ttk.Checkbutton(checks_frame, text="Digits (0-9)", variable=var_digits).grid(row=0, column=1, sticky="w", padx=(12,0))
ttk.Checkbutton(checks_frame, text="Symbols (!@#...)", variable=var_symbols).grid(row=1, column=1, sticky="w", padx=(12,0))

# generate button
generate_btn = ttk.Button(frame, text="Generate Password", command=generate_password)
generate_btn.grid(row=2, column=0, columnspan=3, pady=(12,8), sticky="ew")

# output field
password_var = tk.StringVar()
ttk.Label(frame, text="Generated Password:").grid(row=3, column=0, sticky="w")
password_entry = ttk.Entry(frame, textvariable=password_var, width=40)
password_entry.grid(row=3, column=1, columnspan=2, sticky="w")

# copy button
copy_btn = ttk.Button(frame, text="Copy to Clipboard", command=copy_to_clipboard)
copy_btn.grid(row=4, column=1, pady=(10,0), sticky="w")

# strength label
strength_label = ttk.Label(frame, text="Strength: -")
strength_label.grid(row=4, column=2, pady=(10,0), sticky="e")

# footer / credits
ttk.Label(frame, text="Tip: Use length >= 12 for stronger password.", font=("", 8)).grid(row=5, column=0, columnspan=3, pady=(14,0))

# default generate on start
generate_password()

root.mainloop()
