# Algorithm: Affine Cipher
# Complexity: Θ(n)
# Author: Nuran Askarov


from math import gcd


def affine_cipher_encrypt(plaintext, a, b, alphabet):
    alphabet_len = len(alphabet)

    _validate_key_a(a, alphabet_len)

    ciphertext = ""

    for char in plaintext:
        if char not in alphabet:
            ciphertext += char
            continue

        index = (a * alphabet.index(char) + b) % alphabet_len
        ciphertext += alphabet[index]

    return ciphertext


def affine_cipher_decrypt(ciphertext, a, b, alphabet):
    alphabet_len = len(alphabet)

    _validate_key_a(a, alphabet_len)

    a_inv = pow(a, -1, alphabet_len)
    
    plaintext = ""

    for char in ciphertext:
        if char not in alphabet:
            plaintext += char
            continue

        index = (a_inv * (alphabet.index(char) - b)) % alphabet_len
        plaintext += alphabet[index]

    return plaintext


def _validate_key_a(a, alphabet_len):
    if gcd(a, alphabet_len) != 1:
        raise ValueError("Key a must be coprime with alphabet length")
