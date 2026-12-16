import random

name = input("Enter your name: ")

print("Hello, " + name + "! Welcome to the brawl arena!")
print("You have to fight against one opponent today to prove the king you are still worthy of being his champion.")
print("Let's beginn.")

hp = 100
opponent_hp = 100
round = 1

print(f"You have {hp} hp left")
print(f"Your opponent has {opponent_hp} hp left")

while hp > 0 and opponent_hp > 0:
    
    print(f"Round {round} fight!")

    print("1. super punch")
    print("2. super kick ")
    print("3. star destroyer")

    choice = input("Choose your attack: ")

    if choice == "1":
        punch = random.randint(5, 15)
    elif choice == "2":
        punch = random.randint(6, 12)
    elif choice == "3":
        punch = random.randint(7, 10) 
    else:
        print("Invalid choice, please choose again.")
        continue

    punch = min(punch, opponent_hp);
    opponent_hp -= punch
    print(f"You dealt {punch} damage to your opponent.")

    if opponent_hp > 0:
        opponent_punch = random.randint(3, 11)
        opponent_punch = min(opponent_punch, hp)
        hp -= opponent_punch
        print(f"Your opponent dealt {opponent_punch} damage to you.")

    print(f"You have {hp} hp left")
    print(f"Your opponent has {opponent_hp} hp left")

    round += 1


if hp <= 0 and opponent_hp > 0:
    print("You have lost the fight. And the king beheads you.")
elif opponent_hp <= 0 and hp > 0:
    print("You have won the fight. The king rewards you with a new house.")