import random

def roll_dice():
    return random.randint(1, 6)

def main():
    print(" Dice Rolling Simulator ")

    while True:
        input("Press Enter to roll the dice...")
        dice_value = roll_dice()
        print(f"You rolled: {dice_value}")

        again = input("Do you want to roll again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()
