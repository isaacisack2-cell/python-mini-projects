print("---- CHECK IF YOUR NUMBER IS EVEN OR ODD ------")
try:
    num = int(input("enter your number to check for: "))

    print(f"{num} is EVEN") if num%2==0 else print(f"{num} is ODD")

except Exception as e:
    print("bro kuna shida ya",e)