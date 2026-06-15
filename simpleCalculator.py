print("--------- THIS IS MY FIRST SIMPLE CALCULATOR ------")
try:
    num1 = int(input("enter first number here: "))
    num2 = int(input("enter second number here: "))
    print("num1 + num2 =",num1+num2)
    print("num1 - num2 =",num1-num2)
    print("num1 * num2 =",num1*num2)
    print("num1 / num2 =",num1/num2)
except Exception as e:
    print("oya kuna shida ya ",e)