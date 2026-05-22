# Unique Rock Paper Scissors Game (No Extra Installations Needed)



import tkinter as tk
from tkinter import messagebox
import random

# ---------------- WINDOW ---------------- #

app = tk.Tk()
app.title("Battle Arena - Rock Paper Scissors")
app.geometry("500x550")
app.config(bg="#101820")

# ---------------- GAME DATA ---------------- #

choices = ["Rock", "Paper", "Scissors"]
user_score = 0
computer_score = 0
rounds = 0

# ---------------- FUNCTIONS ---------------- #

def play(user_choice):
    global user_score, computer_score, rounds

    computer_choice = random.choice(choices)
    rounds += 1

    result = ""

    if user_choice == computer_choice:
        result = "It's a Draw 😅"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        user_score += 1
        result = "You Won This Round 🎉"

    else:
        computer_score += 1
        result = "Computer Won This Round 🤖"

    # Updating labels
    user_choice_label.config(text=f"You Chose: {user_choice}")
    computer_choice_label.config(text=f"Computer Chose: {computer_choice}")
    result_label.config(text=result)

    score_label.config(
        text=f"Your Score: {user_score}   |   Computer Score: {computer_score}"
    )

    round_label.config(text=f"Rounds Played: {rounds}")


def reset_game():
    global user_score, computer_score, rounds

    user_score = 0
    computer_score = 0
    rounds = 0

    user_choice_label.config(text="You Chose: -")
    computer_choice_label.config(text="Computer Chose: -")
    result_label.config(text="Game Reset Successfully ✨")

    score_label.config(text="Your Score: 0   |   Computer Score: 0")
    round_label.config(text="Rounds Played: 0")


def exit_game():
    confirm = messagebox.askyesno("Exit", "Do you really want to exit?")
    if confirm:
        app.destroy()

# ---------------- HEADING ---------------- #

heading = tk.Label(
    app,
    text="⚔️ Rock Paper Scissors Arena ⚔️",
    font=("Arial", 20, "bold"),
    bg="#101820",
    fg="#FEE715"
)
heading.pack(pady=20)

# ---------------- RESULT DISPLAY ---------------- #

user_choice_label = tk.Label(
    app,
    text="You Chose: -",
    font=("Arial", 14),
    bg="#101820",
    fg="white"
)
user_choice_label.pack(pady=10)

computer_choice_label = tk.Label(
    app,
    text="Computer Chose: -",
    font=("Arial", 14),
    bg="#101820",
    fg="white"
)
computer_choice_label.pack(pady=10)

result_label = tk.Label(
    app,
    text="Choose Your Move!",
    font=("Arial", 16, "bold"),
    bg="#101820",
    fg="#00FFAA"
)
result_label.pack(pady=20)

# ---------------- BUTTONS ---------------- #

button_frame = tk.Frame(app, bg="#101820")
button_frame.pack(pady=20)

rock_btn = tk.Button(
    button_frame,
    text="🪨 Rock",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#FF6B6B",
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    button_frame,
    text="📄 Paper",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#4ECDC4",
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    button_frame,
    text="✂️ Scissors",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#FFD166",
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

# ---------------- SCORE ---------------- #

score_label = tk.Label(
    app,
    text="Your Score: 0   |   Computer Score: 0",
    font=("Arial", 14, "bold"),
    bg="#101820",
    fg="white"
)
score_label.pack(pady=20)

round_label = tk.Label(
    app,
    text="Rounds Played: 0",
    font=("Arial", 13),
    bg="#101820",
    fg="#FEE715"
)
round_label.pack()

# ---------------- CONTROL BUTTONS ---------------- #

control_frame = tk.Frame(app, bg="#101820")
control_frame.pack(pady=30)

reset_btn = tk.Button(
    control_frame,
    text="Reset Game",
    font=("Arial", 12, "bold"),
    bg="#00C2FF",
    width=14,
    command=reset_game
)
reset_btn.grid(row=0, column=0, padx=10)

exit_btn = tk.Button(
    control_frame,
    text="Exit",
    font=("Arial", 12, "bold"),
    bg="#FF3B3B",
    width=14,
    command=exit_game
)
exit_btn.grid(row=0, column=1, padx=10)

# ---------------- RUN APP ---------------- #

app.mainloop()


