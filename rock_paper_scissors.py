print("🎮 Rock, Paper, Scissors Game 🎮")
import random

choices = ["rock", "paper", "scissors"]
emojis = {
    "rock": "✊",
    "paper": "✋",
    "scissors": "✌️"
}
player_score = 0
computer_score = 0
def get_winner(player, computer):
   def get_winner(player, computer):
    wins = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if player == computer:
        return "tie"
    elif wins[player] == computer:
        return "player"
    else:
        return "computer"

while player_score < 2 and computer_score < 2:
    print("-" * 30)

    player = input("Enter rock, paper, or scissors: ").lower()
    computer = random.choice(choices)

    if player not in choices:
     print("Invalid input. Try again.")
    continue

    print(f"\nYou chose: {player} {emojis[player]}")
    print(f"Computer chose: {computer} {emojis[computer]}")

    result = get_winner(player, computer)
    if result == "tie":
     print("It's a tie!")

    elif result == "player":
      print("You win!")
      player_score += 1

    elif result == "computer":
      print("Computer wins!")
      computer_score += 1

    else:
        print("Invalid input. Try again.")
        continue

    print("Score -> You:", player_score, "| Computer:", computer_score)

    play_again = input("Play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break
if player_score > computer_score:
    print("🎉 You won the game!")
else:
    print("💻 Computer won the game!")