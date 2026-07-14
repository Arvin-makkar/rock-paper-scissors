import random

print("=" * 20)
print("Rock, Paper, Scissors")
print("=" * 20)

print("1) ✊")
print("2) ✋")
print("3) ✌️")

player = int(input("Pick a number :"))
computer = random.randint(1,3)

choices = {1: "✊", 2: "✋", 3: "✌️"}

print(f"You chose {choices[player]}")
print(f"Computer chose {choices[computer]}")

if player == computer:
    print("It's a tie!")
else:
    if (player == 1 and computer == 3) or (player == 2 and computer == 1) or (player == 3 and computer == 2):
        print("You win!")
    else:
        print("Computer wins!")