import random
print("stone paper scissor game...")
choices=["stone","paper","scissor"]
while True:
    user=input("Enter your choice(stone,paper or scissor):")
    computer=random.choice(choices)
    if (user=='stone'and computer=='scissor') or(user=='scissor'and computer=='paper') or (user=='paper' and computer=='stone'):
        print("you win!")
    elif (user=='stone'and computer=='stone') or (user=='scissor'and computer=='scissor') or (user=='paper' and computer=='paper'):
        print("its a tie")
    else:
        print("you lose")