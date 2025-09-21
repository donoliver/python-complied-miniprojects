import random
import string
from operator import index

chars = " " + string.punctuation + string.digits + string.ascii_letters

chars = list(chars)
key = chars.copy()

random.shuffle(key)

#print(f"chars: {chars}")
#print(f"key: {key}")

#ENCRYPT
plain_text = input("Enter a message to encrypt: ")
cypher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cypher_text += key[index]

print(f"original message : {plain_text}")
print(f"encrypted message : {cypher_text}")

#DECRYPT
cypher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cypher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"encrypted message : {cypher_text}")
print(f"original message : {plain_text}")
