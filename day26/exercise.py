import random

answer = random.randint(1,20)

while True:
    player = int(input("Guest the number: "))
    if player == answer:
        print("Right answer!")
        break
    elif player < answer:
        print("Too small")
    else:
        print("Too big")