import random
import string
print("Random Password Generator")

length = int(input("Enter password length: "))

letters = string.ascii_letters
digits = string.digits
symbol= string.punctuation

all_characters = letters + digits + symbol

password=""

for i in range(length):
    password+= random.choice(all_characters)
    
print("\nGenerated password:")
print(password)