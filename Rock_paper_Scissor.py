import tkinter as tk
from tkinter import messagebox
import random

# Game logic
choices = ["Rock", "Paper", "Scissors"]
emojis = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}

def get_computer_choice():
    return random.choice(choices)

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!"
    elif (user == "Rock" and computer == "Scissors") or (user == "Paper" and computer == "Rock") or (user == "Scissors" and computer == "Paper"):
        return "You win!"
    else:
        return "You lose!"

def play_round(user_choice):
    computer_choice = get_computer_choice()
    result = determine_winner(user_choice, computer_choice)
    user_label.config(text=f"Your choice: {emojis[user_choice]} {user_choice}")
    computer_label.config(text=f"Computer's choice: {emojis[computer_choice]} {computer_choice}")
    result_label.config(text=result)

    global user_score, computer_score
    if result == "You win!":
        user_score += 1
    elif result == "You lose!":
        computer_score += 1
    user_score_label.config(text=f"Your Score: {user_score}")
    computer_score_label.config(text=f"Computer Score: {computer_score}")

def reset_game():
    global user_score, computer_score
    user_score = 0
    computer_score = 0
    user_score_label.config(text="Your Score: 0")
    computer_score_label.config(text="Computer Score: 0")
    user_label.config(text="Your choice: -")
    computer_label.config(text="Computer's choice: -")
    result_label.config(text="Result: -")

def exit_game():
    root.destroy()

# ---------- Main UI ----------

root = tk.Tk()
root.title("Rock-Paper-Scissors Game (Premium)")
root.geometry("450x500")
root.configure(bg="#0f172a")
root.resizable(False, False)

# Title
tk.Label(root, text="Rock-Paper-Scissors 🎮",
         font=("Arial", 24, "bold"), fg="white", bg="#0f172a").pack(pady=10)

# User choice buttons
button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack(pady=20)

button_style = {"font": ("Arial", 12, "bold"), "width": 12, "fg": "white", "activeforeground": "white"}

# Rock button (Gold style)
tk.Button(button_frame, text="🪨 Rock", command=lambda: play_round("Rock"), 
          font=button_style["font"], fg="#fff", bg="#d4af37", activebackground="#c8a80a").grid(row=0, column=0, padx=10, pady=5)
# Paper button (Silver style)
tk.Button(button_frame, text="📄 Paper", command=lambda: play_round("Paper"), 
          font=button_style["font"], fg="#fff", bg="#c0c0c0", activebackground="#a0a0a0").grid(row=0, column=1, padx=10, pady=5)
# Scissors button (Deep Navy style)
tk.Button(button_frame, text="✂️ Scissors", command=lambda: play_round("Scissors"), 
          font=button_style["font"], fg="#fff", bg="#0f3460", activebackground="#0d2b4b").grid(row=0, column=2, padx=10, pady=5)

# Display results
user_label = tk.Label(root, text="Your choice: -", bg="#0f172a", fg="white", font=("Arial", 12))
user_label.pack(pady=5)

computer_label = tk.Label(root, text="Computer's choice: -", bg="#0f172a", fg="white", font=("Arial", 12))
computer_label.pack(pady=5)

result_label = tk.Label(root, text="Result: -", bg="#0f172a", fg="white", font=("Arial", 14, "bold"))
result_label.pack(pady=10)

# Scores
user_score = 0
computer_score = 0

user_score_label = tk.Label(root, text="Your Score: 0", bg="#0f172a", fg="white", font=("Arial", 12))
user_score_label.pack(pady=5)

computer_score_label = tk.Label(root, text="Computer Score: 0", bg="#0f172a", fg="white", font=("Arial", 12))
computer_score_label.pack(pady=5)

reset_button = tk.Button(root, text="Reset", command=reset_game, bg="#ef4444", fg="white", font=("Arial", 12, "bold"), width=10)
reset_button.pack(pady=20)
# Exit button
exit_button = tk.Button(root, text="Exit", command=exit_game, bg="#ef4444", fg="white", font=("Arial", 12, "bold"), width=10)
exit_button.pack(pady=20)

# Run
root.mainloop()