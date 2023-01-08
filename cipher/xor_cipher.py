# Algorithm: XOR Cipher
# Complexity: Θ(n)
# Author: Nuran Askarov


def xor_cipher_encrypt(plaintext, key):
    key_len = len(key)

    ciphertext = ""

    for i, char in enumerate(plaintext):
        key_char = key[i % key_len]
        ciphertext += chr(ord(char) ^ ord(key_char))

    return ciphertext


def xor_cipher_decrypt(plaintext, key):
    return xor_cipher_encrypt(plaintext, key)
