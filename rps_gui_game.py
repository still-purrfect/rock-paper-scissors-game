import tkinter as tk
import random
import winsound
import json

# ============================
# FILE STORAGE
# ============================
LEADERBOARD_FILE = "leaderboard.json"

# ============================
# GAME DATA
# ============================
choices = ["rock", "paper", "scissors"]

emojis = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌️"
}

wins = {
    "rock": "scissors",
    "scissors": "paper",
    "paper": "rock"
}

# ============================
# STATE
# ============================
player_score = 0
computer_score = 0
ties = 0

win_streak = 0
best_streak = 0

difficulty = "easy"
last_move = None

leaderboard = []

# ============================
# LOAD / SAVE
# ============================
def load_leaderboard():
    try:
        with open(LEADERBOARD_FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_leaderboard():
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(leaderboard, f)

# ============================
# STATS
# ============================
def win_percentage():
    total = player_score + computer_score + ties
    return round((player_score / total) * 100, 1) if total > 0 else 0

# ============================
# SOUND
# ============================
def sound(t):
    if t == "click":
        winsound.Beep(400, 80)
    elif t == "win":
        winsound.Beep(800, 150)
    elif t == "lose":
        winsound.Beep(250, 200)
    elif t == "tie":
        winsound.Beep(500, 100)

# ============================
# AI
# ============================
def computer_choice():
    global last_move

    if difficulty == "easy":
        return random.choice(choices)

    elif difficulty == "medium":
        return random.choices(choices, weights=[0.4, 0.3, 0.3])[0]

    else:
        if last_move and random.random() < 0.7:
            counter = {
                "rock": "paper",
                "paper": "scissors",
                "scissors": "rock"
            }
            return counter[last_move]
        return random.choice(choices)

# ============================
# WIN LOGIC
# ============================
def winner(player, comp):
    if player == comp:
        return "tie"
    elif wins[player] == comp:
        return "player"
    else:
        return "computer"

# ============================
# LEADERBOARD
# ============================
def update_leaderboard(result):
    global leaderboard

    if result == "player":
        leaderboard.append("PLAYER WIN")
    elif result == "computer":
        leaderboard.append("COMPUTER WIN")
    else:
        leaderboard.append("TIE")

    leaderboard = leaderboard[-5:]
    save_leaderboard()

    leaderboard_label.config(
        text="🏆 Leaderboard:\n" + "\n".join(leaderboard)
    )

# ============================
# GAME PLAY
# ============================
def play(choice):
    global player_score, computer_score, ties
    global win_streak, best_streak, last_move

    sound("click")

    comp = computer_choice()
    last_move = choice

    result = winner(choice, comp)

    if result == "player":
        player_score += 1
        win_streak += 1
        best_streak = max(best_streak, win_streak)
        sound("win")

    elif result == "computer":
        computer_score += 1
        win_streak = 0
        sound("lose")

    else:
        ties += 1
        win_streak = 0
        sound("tie")

    update_leaderboard(result)

    # GAME DISPLAY
    result_label.config(
        text=f"You: {choice} {emojis[choice]}\n"
             f"Computer: {comp} {emojis[comp]}\n"
             f"Result: {result.upper()}"
    )

    score_label.config(
        text=f"You: {player_score} | Computer: {computer_score} | Ties: {ties}"
    )

    stats_label.config(
        text=f"🔥 Streak: {win_streak} | 🏆 Best: {best_streak} | 📊 Win%: {win_percentage()}%"
    )

    # END GAME
    if player_score == 3 or computer_score == 3:
        if player_score > computer_score:
            result_label.config(text="🎉 YOU WON THE MATCH!")
        else:
            result_label.config(text="💻 COMPUTER WON THE MATCH!")
        disable_buttons()

# ============================
# RESET
# ============================
def reset():
    global player_score, computer_score, ties
    global win_streak, best_streak, last_move

    player_score = computer_score = ties = 0
    win_streak = best_streak = 0
    last_move = None

    result_label.config(text="Choose your move 🎮")
    score_label.config(text="You: 0 | Computer: 0 | Ties: 0")
    stats_label.config(text="🔥 Streak: 0 | 🏆 Best: 0 | 📊 Win%: 0%")

    rock_btn.config(state="normal")
    paper_btn.config(state="normal")
    scissors_btn.config(state="normal")

# ============================
# UI CONTROL
# ============================
def disable_buttons():
    rock_btn.config(state="disabled")
    paper_btn.config(state="disabled")
    scissors_btn.config(state="disabled")

def set_diff(level):
    global difficulty
    difficulty = level
    diff_label.config(text=f"Difficulty: {difficulty.upper()}")

# ============================
# LEADERBOARD LOAD
# ============================
leaderboard = load_leaderboard()

# ============================
# GUI
# ============================
root = tk.Tk()
root.title("🔥 RPS ARCADE GAME")
root.geometry("480x600")
root.config(bg="#0b0f1a")

# TITLE
tk.Label(
    root,
    text="🎮 ROCK PAPER SCISSORS",
    font=("Arial", 20, "bold"),
    bg="#0b0f1a",
    fg="#00d4ff"
).pack(pady=10)

# DIFFICULTY
diff_label = tk.Label(root, text="Difficulty: EASY",
                      bg="#0b0f1a", fg="#b388ff")
diff_label.pack()

# SCORE
score_label = tk.Label(root, text="You: 0 | Computer: 0 | Ties: 0",
                       bg="#0b0f1a", fg="white")
score_label.pack(pady=5)

# STATS
stats_label = tk.Label(root, text="🔥 Streak: 0 | 🏆 Best: 0 | 📊 Win%: 0%",
                       bg="#0b0f1a", fg="#ffd166")
stats_label.pack()

# LEADERBOARD
leaderboard_label = tk.Label(root, text="🏆 Leaderboard:",
                             bg="#0b0f1a", fg="#06d6a0", justify="left")
leaderboard_label.pack(pady=5)

# RESULT BOX
result_label = tk.Label(
    root,
    text="Choose your move 🎮",
    bg="#1b1f36",
    fg="white",
    font=("Arial", 12),
    padx=10,
    pady=10
)
result_label.pack(pady=10, fill="x", padx=20)

# BUTTON STYLE
btn = {"font": ("Arial", 12, "bold"), "width": 18, "bd": 0}

rock_btn = tk.Button(root, text="Rock ✊", bg="#ff4d6d", fg="white",
                     command=lambda: play("rock"), **btn)
paper_btn = tk.Button(root, text="Paper ✋", bg="#4cc9f0", fg="white",
                      command=lambda: play("paper"), **btn)
scissors_btn = tk.Button(root, text="Scissors ✌️", bg="#9b5de5", fg="white",
                         command=lambda: play("scissors"), **btn)

rock_btn.pack(pady=5)
paper_btn.pack(pady=5)
scissors_btn.pack(pady=5)

# RESET
tk.Button(root, text="Restart 🔄", bg="#ffd166", fg="black",
          font=("Arial", 12, "bold"), command=reset).pack(pady=10)

# DIFFICULTY
frame = tk.Frame(root, bg="#0b0f1a")
frame.pack(pady=10)

tk.Button(frame, text="Easy", command=lambda: set_diff("easy")).pack(side="left", padx=5)
tk.Button(frame, text="Medium", command=lambda: set_diff("medium")).pack(side="left", padx=5)
tk.Button(frame, text="Hard", command=lambda: set_diff("hard")).pack(side="left", padx=5)

root.mainloop()