import random

def play():
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    
    user_choice = input("Enter Rock, Paper, or Scissors: ").lower()
    
    if user_choice not in options:
        print(" Invalid choice! Please choose Rock, Paper, or Scissors.")
        return
    
    print(f"🖥 Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("🤝 It's a tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print(" You win!")
    else:
        print(" You lose!")

def main():
    print(" Rock, Paper, Scissors Game")
    while True:
        play()
        again = input("Play again? (yes/no): ").lower()
        if again != "yes":
            print(" Thanks for playing!")
            break

if __name__ == "__main__":
    main()
