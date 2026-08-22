print("--- CHANGE UNITS OF TEMPERATURE IN ℃, ℉, K ----")

try:
    temp = int(input("enter your readings in ℃"))
    farenheight = 32+(5/9)*temp
    print("Temperature in farenheight is ",farenheight)

except Exception as e:
    print("sorry kuna shida ya",e)