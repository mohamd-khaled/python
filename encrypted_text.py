import string
import random

chars = " " + string.punctuation + string.ascii_letters + string.digits

chars = list(chars)
key = list.copy(chars)

random.shuffle(key)

plain_text = input("enter your message ")
encrypted_text = ""

for letter in plain_text:
    index = chars.index(letter)
    encrypted_text += key[index]

print(f"original message {plain_text}")
print(f"encrypted message {encrypted_text}")