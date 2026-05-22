import random
player_score = 0
computer_score = 0
rounds = 5
print(" Dice Game - 5 Rounds")
for i in range(1, rounds + 1):
    input(f"\nRound {i} - Press Enter to roll...")

    player = random.randint(1, 6)
    computer = random.randint(1, 6)
    print("You rolled:", player)
    print("Computer rolled:", computer)

    if player > computer:
        print(" You win this round!")
        player_score += 1
    elif player < computer:
        print(" Computer wins this round!")
        computer_score += 1
    else:
        print(" Tie!")

    print("Score -> You:", player_score, "| Computer:", computer_score)

    print("\n Final Result:")
    if player_score > computer_score:
        print(" You are the overall winner!")
    elif player_score < computer_score:
        print("Computer is the overall winner!")        
    else:
      print(" Match Draw!")