import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

if length >= 4:
    password = generate_password(length)
    print("Your generated password:", password)
else:
    print("Password length must be at least 4.")
    print("hello world!!")