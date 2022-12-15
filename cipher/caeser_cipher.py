# Algorithm: Caeser Cipher
# Complexity: Θ(n)
# Author: Nuran Askarov


def caeser_cipher_encrypt(plaintext, shift, alphabet):
    alphabet_len = len(alphabet)
    
    ciphertext = ""

    for char in plaintext:
        if char not in alphabet:
            ciphertext += char
            continue

        index = (alphabet.index(char) + shift) % alphabet_len
        ciphertext += alphabet[index]

    return ciphertext
    

def caeser_cipher_decrypt(ciphertext, shift, alphabet):
    return caeser_cipher_encrypt(ciphertext, -shift, alphabet)
