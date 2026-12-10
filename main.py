import random

name = input("Enter your name:")

print("Hello, " + name + "! Welcome to the brawl arena!")
print("You have to fight against one opponent today to prove the king you are still worthy of being his champion.")
print("Lets beginn.")

hp = 100
opponent_hp = 100

round_1 = 1

while hp > 0 and opponent_hp > 0:
    print("fight!")
    if opponent_hp < 0 or hp < 0:
                break
    round_1 += 1
    punch = random.randint(3, 11)
    opponent_punch = random.randint(3, 11)
    opponent_hp -= punch
    hp -= opponent_punch
    print(f"You have {hp} hp left")
    print(f"Your opponent has {opponent_hp} hp left")
    if round_1 == 2:
        print("The Next round starts soon.")
        break
    else:
        continue

   
while True and round_1 == 2 and hp > 0 and opponent_hp > 0:
    print("next round.")
    print(f"{name} has {round_1} rounds left")

    while round_1 < 10:
            print("/n1. super punch")
            print("2. super kick ")
            print("3. star destroyer")
            
            Choice = input("Choose your attack: ")
            
            if Choice == "1":
                 punch = random.randint(5, 15)
            elif Choice == "2":
                 punch = random.randint(6, 12)
            elif Choice == "3":
                 punch = random.randint(7, 10) 
            else:
                 print("Invalid choice. please choose again.")

            if Choice in ["1", "2", "3"]:
                 opponent_punch = random.randint(3, 11)
                 punch = random.randint(3, 11)
                 opponent_hp -= punch
                 hp -= opponent_punch
                 print(f"You have {hp} hp left")
                 print(f"Your opponent has {opponent_hp} hp left")

                 if opponent_hp < 0 or hp < 0:
                        break
            for round_1 in range(2, 14):
                    print(f"Round {round_1} begins!")
                    punch = random.randint(3, 11)
                    opponent_punch = random.randint(3, 11)
                    opponent_hp -= punch
                    hp -= opponent_punch
                    print(f"You have {hp} hp left")
                    print(f"Your opponent has {opponent_hp} hp left")


        

    if hp <= 0 and opponent_hp > 0:
        print("You have lost the fight. And the king beheads you. ")
    elif opponent_hp <= 0 and hp > 0:
        print("You have won the fight. The king rewards you with a new house.")
    elif hp <= 0 and opponent_hp <= 0:
        print("The fight ended in a draw. The king is disspleased and orders you to be executed.")
    elif hp == 0 or opponent_hp == 0:
        print("The fight has ended.")
    else:
        print("continue fighting to the end.")