import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

history = []

# ---------- Functions ----------

def generate_password():
    length = length_scale.get()
    mode = mode_var.get()
    custom = custom_entry.get()

    chars = ""

    if mode == "Easy":
        chars = string.ascii_lowercase
    elif mode == "Strong":
        chars = string.ascii_letters + string.digits
    elif mode == "Ultra":
        chars = string.ascii_letters + string.digits + string.punctuation

    if custom:
        chars += custom

    if not chars:
        messagebox.showerror("Error", "No characters selected!")
        return

    password = ''.join(random.choice(chars) for _ in range(length))
    result_var.set(password)

    update_history(password)
    check_strength(password)


def regenerate_password():
    generate_password()


def update_history(password):
    history.insert(0, password)
    if len(history) > 5:
        history.pop()

    history_box.delete(0, tk.END)
    for p in history:
        history_box.insert(tk.END, p)


def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())


def reset_all():
    result_var.set("")
    custom_entry.delete(0, tk.END)
    history_box.delete(0, tk.END)
    strength_label.config(text="Strength: -")


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    levels = ["Weak", "Medium", "Strong", "Very Strong"]
    strength_label.config(text=f"Strength: {levels[score-1] if score else 'Weak'}")


def update_length_label(val):
    length_display.config(text=f"Length: {int(float(val))}")


# ---------- UI ----------

root = tk.Tk()
root.title("🔐 Smart Password Generator")
root.geometry("550x600")
root.configure(bg="#1a1a2e")

# Card Frame
card = tk.Frame(root, bg="#16213e", bd=2, relief="ridge")
card.pack(pady=20, padx=20, fill="both", expand=True)

# Title
tk.Label(card, text="Password Generator",
         font=("Arial", 18, "bold"),
         bg="#16213e", fg="white").pack(pady=10)

# Mode Dropdown
mode_var = tk.StringVar(value="Strong")
ttk.Label(card, text="Select Mode:").pack()
ttk.Combobox(card, textvariable=mode_var,
             values=["Easy", "Strong", "Ultra"]).pack(pady=5)

# Length
length_display = tk.Label(card, text="Length: 12",
                          bg="#16213e", fg="white")
length_display.pack()

length_scale = tk.Scale(card, from_=4, to=32,
                        orient="horizontal",
                        command=update_length_label)
length_scale.set(12)
length_scale.pack(pady=10)

# Custom Characters
tk.Label(card, text="Custom Characters (optional):",
         bg="#16213e", fg="white").pack()

custom_entry = tk.Entry(card)
custom_entry.pack(pady=5)

# Generate Buttons
btn_frame = tk.Frame(card, bg="#16213e")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Generate",
          command=generate_password,
          bg="#0f3460", fg="white").grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Regenerate",
          command=regenerate_password,
          bg="#533483", fg="white").grid(row=0, column=1, padx=5)

# Result
result_var = tk.StringVar()
tk.Entry(card, textvariable=result_var,
         font=("Arial", 14),
         justify="center").pack(pady=10)

# Strength
strength_label = tk.Label(card, text="Strength: -",
                          bg="#16213e", fg="white")
strength_label.pack()

# History
tk.Label(card, text="Password History",
         bg="#16213e", fg="white").pack(pady=5)

history_box = tk.Listbox(card, height=5)
history_box.pack(pady=5)

# Bottom Buttons
bottom = tk.Frame(card, bg="#16213e")
bottom.pack(pady=10)

tk.Button(bottom, text="Copy",
          command=copy_password,
          bg="#10b981", fg="white").grid(row=0, column=0, padx=5)

tk.Button(bottom, text="Reset",
          command=reset_all,
          bg="#f59e0b", fg="white").grid(row=0, column=1, padx=5)

tk.Button(bottom, text="Exit",
          command=root.destroy,
          bg="#ef4444", fg="white").grid(row=0, column=2, padx=5)

# Run
root.mainloop()