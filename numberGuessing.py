import random

computer = random.randint(1,20)
while True:
    user = int(input("unakisia namba gani(1-20): "))
    if user > computer:
        print("too high")
    elif user < computer:
        print("too low")
    else:
        print("exactlly correct")
        break