import AES_functions
import numpy as np
#This is the controller script for this AES project
#This allows control over the number of rounds, key size etc

#load PT and key
# with open("plainText.txt", "r") as file:
#     plaintext = file.read()

# with open ("key.txt", "r") as file:
#     keyFile = file.read()

#key expansion
key = b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09\x0a\x0b\x0c\x0d\x0e\x0f'

AES_functions.keyExpansion(key)
















#pre round transformation

#start rounds

#subBytes

#shiftRows

#mixColumns (not last round)

#keyXor