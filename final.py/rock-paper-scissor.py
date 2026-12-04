import customtkinter as ctk
import random
import csv
import os

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Rock Paper Scissors")
app.geometry("450x600")
app.configure(fg_color="#FFF5CC")

wins = 0
losses = 0
ties = 0
history = []
file_name = "game_history.csv"

# Load previous games
if os.path.exists(file_name):
    with open(file_name, "r") as file:
        reader = csv.DictReader(file)
        for game in reader:
            history.append(game)
            if game["Result"] == "You win!":
                wins += 1
            elif game["Result"] == "You lose!":
                losses += 1
            else:
                ties += 1

# bottom half screen
def update_screen():
    score_label.configure(
        text=f"Wins: {wins} | Losses: {losses} | Ties: {ties}"
    )

    history_box.delete("1.0", "end")
    for game in history[-10:]:
        history_box.insert(
            "end",
            f'{game["Player"]} vs {game["Computer"]} - {game["Result"]}\n'
        )

# Save games to CSV
def save_games():
    with open(file_name, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["Player", "Computer", "Result"]
        )
        writer.writeheader()
        writer.writerows(history)

# Playing the game
def play(choice):
    global wins, losses, ties

    computer = random.choice(["Rock", "Paper", "Scissors"])

    if choice == computer:
        result = "It's a tie!"
        ties += 1
    elif (choice == "Rock" and computer == "Scissors"
          or choice == "Paper" and computer == "Rock"
          or choice == "Scissors" and computer == "Paper"):
        result = "You WINNN!"
        wins += 1
    else:
        result = "You lose (boooo)"
        losses += 1

    computer_label.configure(text=f"Computer choses: {computer}")
    result_label.configure(text=result)

    history.append({
        "Player": choice,
        "Computer": computer,
        "Result": result
    })

    update_screen()
    save_games()

# Reseting game area
def reset():
    global wins, losses, ties
    wins, losses, ties = 0, 0, 0
    history.clear()

    computer_label.configure(text="Computer chose:")
    result_label.configure(text="Choose your move now!")

    update_screen()
    save_games()


# The interface
ctk.CTkLabel(
    app, text="Rock Paper Scissors Game",
    font=("Times New Roman", 26, "bold"),
    text_color="#493737"
).pack(pady=20)

ctk.CTkLabel(
    app,
    text="Hiii! Choose your move now!",
    text_color="#A96869",
    font=("Times New Roman", 15)
).pack(pady=5)

for choice in ["Rock", "Paper", "Scissors"]:
    ctk.CTkButton(
        app, 
        text=choice,
        font=("Times New Roman", 17),
        text_color="#FFFFFF",
        fg_color="#493737",
        command=lambda move=choice: play(move)
    ).pack(pady=7)

computer_label = ctk.CTkLabel(
    app, 
    text="Computer turn:",
    text_color="#FF0000",
   font=("Times New Roman", 26, "bold")
)
computer_label.pack(pady=15)

result_label = ctk.CTkLabel(
    app, 
    text="Good luck!",
    text_color="#FF0000",
    font=("Times New Roman", 26, "bold")
)
result_label.pack(pady=5)

score_label = ctk.CTkLabel(
    app, 
    text=f"Wins: {wins} | Losses: {losses} | Ties: {ties}",
    text_color="#A96869",
    font=("Times New Roman", 15)
)
score_label.pack(pady=10)

ctk.CTkButton(
    app, 
    text="Reset Game", 
    text_color="#FFFFFF",
    font=("Times New Roman", 17),
    fg_color="#493737",
    command=reset
    ).pack(pady=10)

ctk.CTkLabel(
    app, 
    text="Game History", 
    text_color="#A96869",
    font=("Times New Roman", 18)).pack(pady=5)

history_box = ctk.CTkTextbox(
    app, 
    width=380, 
    height=130,
    font=("Times New Roman", 15),
)
history_box.pack(pady=10)

update_screen()
app.mainloop()