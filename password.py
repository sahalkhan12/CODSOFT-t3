import random
import string

print("Password Generator")

length = int(input("Enter password length: "))

# mix of letters, digits and symbols
characters = string.ascii_letters + string.digits + string.punctuation

password = "".join(random.choice(characters) for _ in range(length))

print("Generated Password:", password)
