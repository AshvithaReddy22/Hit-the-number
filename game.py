import tkinter as tk
from tkinter import messagebox
import random

# ---------------- GAME SETUP ----------------
secret_number = random.randint(1, 100)
attempts = 0

# ---------------- BRIGHT COLOR PALETTE ----------------
BG = "#fff3b0"        # bright soft yellow background
CARD = "#ffffff"      # white card
TEXT = "#222222"      # dark text for contrast
ACCENT = "#ff6b6b"    # bright red (buttons)
ACCENT_2 = "#4dabf7"  # bright blue (restart)
GOOD = "#2ecc71"      # green success
WARN = "#ffb703"      # orange warning

# ---------------- GAME LOGIC ----------------
def check_guess():
    global attempts
    attempts += 1

    try:
        guess = int(entry.get())
        diff = abs(secret_number - guess)

        if guess < secret_number:
            if diff > 20:
                result_label.config(text="📉 Way too low!", fg=ACCENT)
            else:
                result_label.config(text="📉 A bit low!", fg=ACCENT)

        elif guess > secret_number:
            if diff > 20:
                result_label.config(text="📈 Way too high!", fg=ACCENT)
            else:
                result_label.config(text="📈 A bit high!", fg=ACCENT)

        else:
            result_label.config(
                text=f"🎉 You Win in {attempts} tries!",
                fg=GOOD
            )
            messagebox.showinfo("Winner", f"You guessed it in {attempts} attempts!")

        attempts_label.config(text=f"Attempts: {attempts}")

    except:
        result_label.config(text="⚠ Enter a valid number!", fg=WARN)


def restart_game():
    global secret_number, attempts
    secret_number = random.randint(1, 100)
    attempts = 0
    entry.delete(0, tk.END)
    result_label.config(text="")
    attempts_label.config(text="Attempts: 0")


# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("🎯 Guess The Number")
root.geometry("600x420")
root.configure(bg=BG)
root.resizable(False, False)

# ---------------- CARD ----------------
card = tk.Frame(root, bg=CARD, bd=0)
card.place(relx=0.5, rely=0.5, anchor="center", width=430, height=330)

# ---------------- TITLE ----------------
title = tk.Label(
    card,
    text="🎯 Guess The Number",
    font=("Helvetica", 22, "bold"),
    bg=CARD,
    fg="#ff6b6b"
)
title.pack(pady=(20, 5))

subtitle = tk.Label(
    card,
    text="Pick a number between 1 and 100",
    font=("Helvetica", 11),
    bg=CARD,
    fg=TEXT
)
subtitle.pack()

# ---------------- INPUT ----------------
entry = tk.Entry(
    card,
    font=("Helvetica", 16),
    justify="center",
    bg="#f1f1f1",
    fg=TEXT,
    relief="flat",
    highlightthickness=2,
    highlightbackground="#4dabf7",
    highlightcolor="#ff6b6b"
)
entry.pack(pady=18, ipady=6)

# ---------------- BUTTON STYLE ----------------
def make_button(text, color, command):
    return tk.Button(
        card,
        text=text,
        command=command,
        bg=color,
        fg="white",
        font=("Helvetica", 12, "bold"),
        relief="flat",
        activebackground=color,
        activeforeground="white",
        cursor="hand2",
        padx=12,
        pady=6
    )

check_btn = make_button("Check Guess", ACCENT, check_guess)
check_btn.pack(pady=5)

restart_btn = make_button("Restart Game", ACCENT_2, restart_game)
restart_btn.pack(pady=5)

# ---------------- RESULT ----------------
result_label = tk.Label(
    card,
    text="",
    font=("Helvetica", 12, "bold"),
    bg=CARD,
    fg=TEXT
)
result_label.pack(pady=12)

# ---------------- ATTEMPTS ----------------
attempts_label = tk.Label(
    card,
    text="Attempts: 0",
    font=("Helvetica", 10),
    bg=CARD,
    fg=TEXT
)
attempts_label.pack()

root.mainloop()