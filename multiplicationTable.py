print("------ MULTIPLICATION TABLE -----")

try:
    while True:
        print("write 1111 to exit")
        num = int(input("enter any number to get its multiplication table: "))

        
        if num == 1111:
            print("you exit bye")
            break

        for i in range(12):
            print(f"{num} * {i+1} = {num*(i+1)}")

except Exception as e:
    print("bro umekosea kuna shida ya",e)