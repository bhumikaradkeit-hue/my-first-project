import tkinter as tk
from tkinter import messagebox, ttk
import random
import string
import csv
import os

from sklearn.tree import DecisionTreeClassifier


# =====================================================
# MAIN WINDOW
# =====================================================

root = tk.Tk()
root.title("Smart Password Generator")
root.geometry("500x850")
root.configure(bg="#F0F8FF")
root.resizable(False, False)

password = tk.StringVar()
length = tk.IntVar(value=12)
strength_text = tk.StringVar(value="Password strength: —")
history = []
count = 0

symbols = "@#$%&*!?"
HISTORY_FILE = "password_history.csv"


# =====================================================
# DECISION TREE MODEL
# =====================================================

# Features:
# [Length, Uppercase, Lowercase, Digit, Symbol]
# Labels: 0 = Weak, 1 = Medium, 2 = Strong

X = [
    [3, 0, 1, 1, 1],
    [4, 0, 1, 1, 1],
    [5, 0, 1, 1, 1],
    [6, 0, 1, 1, 1],
    [7, 1, 1, 1, 1],
    [8, 1, 1, 1, 1],
    [9, 1, 1, 1, 1],
    [10, 1, 1, 1, 1],
    [11, 1, 1, 1, 1],
    [12, 1, 1, 1, 1],
    [13, 1, 1, 1, 1],
    [14, 1, 1, 1, 1],
    [15, 1, 1, 1, 1],
    [16, 1, 1, 1, 1],
]

y = [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2]

model = DecisionTreeClassifier(criterion="entropy", random_state=42)
model.fit(X, y)


def predict_strength(value):
    """Predict a simple strength category using the trained decision tree."""
    features = [[
        len(value),
        int(any(ch.isupper() for ch in value)),
        int(any(ch.islower() for ch in value)),
        int(any(ch.isdigit() for ch in value)),
        int(any(ch in symbols for ch in value)),
    ]]
    result = int(model.predict(features)[0])
    return ["Weak", "Medium", "Strong"][result]


# =====================================================
# PASSWORD VISIBILITY
# =====================================================

def toggle_password():
    if pass_box.cget("show") == "*":
        pass_box.config(show="")
        show_btn.config(text="Hide")
    else:
        pass_box.config(show="*")
        show_btn.config(text="Show")


# =====================================================
# HISTORY
# =====================================================

def save_history(value, strength):
    global count
    count += 1
    history.append((count, value, strength))

    file_exists = os.path.exists(HISTORY_FILE)
    try:
        with open(HISTORY_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["No.", "Password", "Strength"])
            writer.writerow([count, value, strength])
    except OSError as error:
        messagebox.showwarning("Save warning", f"Password generated, but history could not be saved:\n{error}")


def show_history():
    if not history:
        messagebox.showinfo("History", "No passwords generated in this session yet.")
        return

    window = tk.Toplevel(root)
    window.title("Generated Password History")
    window.geometry("460x350")
    window.configure(bg="#F0F8FF")

    columns = ("number", "password", "strength")
    tree = ttk.Treeview(window, columns=columns, show="headings", height=12)
    tree.heading("number", text="No.")
    tree.heading("password", text="Password")
    tree.heading("strength", text="Strength")
    tree.column("number", width=45, anchor="center")
    tree.column("password", width=260)
    tree.column("strength", width=100, anchor="center")
    tree.pack(fill="both", expand=True, padx=12, pady=12)

    for item in history:
        tree.insert("", "end", values=item)


# =====================================================
# GENERATE PASSWORD
# =====================================================

def generate():
    name = name_e.get().strip()
    num = num_e.get().strip()
    sym = sym_e.get().strip()
    requested_length = length.get()

    if not name.isalpha() or len(name) > 10:
        messagebox.showerror("Invalid name", "Name must contain letters only (maximum 10 letters).")
        return

    if not num.isdigit() or len(num) > 4:
        messagebox.showerror("Invalid number", "Number must contain digits only (maximum 4 digits).")
        return

    if not sym or len(sym) > 2 or any(ch not in symbols for ch in sym):
        messagebox.showerror("Invalid symbol", "Enter 1 or 2 symbols from: @ # $ % & * ! ?")
        return

    # Ensure the requested password can include the supplied name, number and symbol.
    if requested_length < len(name) + len(num) + len(sym):
        messagebox.showerror(
            "Length too short",
            "Choose a password length at least as long as the name, number and symbol inputs combined."
        )
        return

    # Include the supplied details and add random characters to reach the selected length.
    required_parts = list(name) + list(num) + list(sym)
    remaining = requested_length - len(required_parts)

    character_pool = string.ascii_letters + string.digits + symbols
    generated_chars = required_parts + random.choices(character_pool, k=remaining)
    random.shuffle(generated_chars)

    generated_password = "".join(generated_chars)
    strength = predict_strength(generated_password)

    password.set(generated_password)
    strength_text.set(f"Password strength: {strength}")
    strength_label.config(
        fg={"Weak": "#D32F2F", "Medium": "#E68A00", "Strong": "#16803C"}[strength]
    )
    save_history(generated_password, strength)


def copy_password():
    value = password.get()
    if not value:
        messagebox.showinfo("Copy password", "Generate a password first.")
        return
    root.clipboard_clear()
    root.clipboard_append(value)
    root.update()
    messagebox.showinfo("Copied", "Password copied to clipboard.")


def clear_fields():
    name_e.delete(0, tk.END)
    num_e.delete(0, tk.END)
    sym_e.delete(0, tk.END)
    password.set("")
    strength_text.set("Password strength: —")
    strength_label.config(fg="#263238")


# =====================================================
# USER INTERFACE
# =====================================================

title_label = tk.Label(
    root,
    text="SMART PASSWORD GENERATOR",
    font=("Arial", 18, "bold"),
    bg="#F0F8FF",
    fg="#173B57",
)
title_label.pack(pady=(22, 8))

subtitle = tk.Label(
    root,
    text="Create a password and estimate its strength",
    font=("Arial", 10),
    bg="#F0F8FF",
    fg="#526777",
)
subtitle.pack(pady=(0, 18))

form = tk.Frame(root, bg="#F0F8FF")
form.pack(fill="x", padx=35)

def add_field(label_text, hint):
    tk.Label(
        form, text=label_text, font=("Arial", 11, "bold"),
        bg="#F0F8FF", fg="#263238"
    ).pack(anchor="w", pady=(8, 3))
    entry = tk.Entry(form, font=("Arial", 12), relief="solid", bd=1)
    entry.pack(fill="x", ipady=7)
    tk.Label(
        form, text=hint, font=("Arial", 8),
        bg="#F0F8FF", fg="#687D8D"
    ).pack(anchor="w", pady=(2, 0))
    return entry

name_e = add_field("Enter name", "Letters only, maximum 10 characters")
num_e = add_field("Enter number", "Digits only, maximum 4 digits")
sym_e = add_field("Choose symbol(s)", "Use 1 or 2 of these: @ # $ % & * ! ?")

tk.Label(
    form, text="Password length", font=("Arial", 11, "bold"),
    bg="#F0F8FF", fg="#263238"
).pack(anchor="w", pady=(18, 5))

length_scale = tk.Scale(
    form, from_=8, to=16, orient="horizontal",
    variable=length, bg="#F0F8FF", fg="#263238",
    highlightthickness=0, troughcolor="#B7D7EA",
    font=("Arial", 9)
)
length_scale.pack(fill="x")

generate_btn = tk.Button(
    root, text="Generate Password", command=generate,
    font=("Arial", 12, "bold"), bg="#286A9B", fg="white",
    activebackground="#1D527A", activeforeground="white",
    relief="flat", cursor="hand2"
)
generate_btn.pack(fill="x", padx=35, pady=(22, 12), ipady=9)

output_frame = tk.Frame(root, bg="#FFFFFF", bd=1, relief="solid")
output_frame.pack(fill="x", padx=35, pady=8)

tk.Label(
    output_frame, text="Generated Password",
    font=("Arial", 10, "bold"), bg="#FFFFFF", fg="#263238"
).pack(anchor="w", padx=12, pady=(10, 5))

password_row = tk.Frame(output_frame, bg="#FFFFFF")
password_row.pack(fill="x", padx=12, pady=(0, 12))

pass_box = tk.Entry(
    password_row, textvariable=password, font=("Consolas", 12),
    show="*", state="readonly", readonlybackground="#FFFFFF",
    relief="solid", bd=1
)
pass_box.pack(side="left", fill="x", expand=True, ipady=7)

show_btn = tk.Button(
    password_row, text="Show", command=toggle_password,
    font=("Arial", 9), bg="#DCEAF3", fg="#173B57",
    relief="flat", cursor="hand2"
)
show_btn.pack(side="left", padx=(7, 0), ipadx=8, ipady=5)

strength_label = tk.Label(
    root, textvariable=strength_text,
    font=("Arial", 11, "bold"), bg="#F0F8FF", fg="#263238"
)
strength_label.pack(pady=(10, 12))

action_frame = tk.Frame(root, bg="#F0F8FF")
action_frame.pack(fill="x", padx=35)

tk.Button(
    action_frame, text="Copy", command=copy_password,
    font=("Arial", 10, "bold"), bg="#2E7D64", fg="white",
    relief="flat", cursor="hand2"
).pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 5))

tk.Button(
    action_frame, text="History", command=show_history,
    font=("Arial", 10, "bold"), bg="#536D8A", fg="white",
    relief="flat", cursor="hand2"
).pack(side="left", fill="x", expand=True, ipady=8, padx=5)

tk.Button(
    action_frame, text="Clear", command=clear_fields,
    font=("Arial", 10, "bold"), bg="#B65C5C", fg="white",
    relief="flat", cursor="hand2"
).pack(side="left", fill="x", expand=True, ipady=8, padx=(5, 0))

footer = tk.Label(
    root,
    text="Built with Python • Tkinter • Scikit-learn",
    font=("Arial", 9), bg="#F0F8FF", fg="#718391"
)
footer.pack(side="bottom", pady=18)

root.mainloop()
