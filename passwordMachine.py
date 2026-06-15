import random
import string

pool = string.ascii_letters + string.digits + string.punctuation

def generate(urefu=8):
    password = ""
    for i in range(urefu):
        char = random.choice(pool)
        password  += char
    return password

urefu = int(input("write length of password you want: "))
count = int(input("how many password do you want: "))

for i in range(count):
    print(f"{i+1}.",generate(urefu))