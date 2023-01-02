# Algorithm: Vigenère Cipher
# Complexity: Θ(n)
# Author: Nuran Askarov


def vigenere_cipher_encrypt(plaintext, key, alphabet):
    alphabet_len = len(alphabet)
    key_len = len(key)
    key_idx = 0
    
    ciphertext = ""

    for char in plaintext:
        if char not in alphabet:
            ciphertext += char
            continue

        shift = alphabet.index(key[key_idx % key_len])
        
        index = (alphabet.index(char) + shift) % alphabet_len
        
        ciphertext += alphabet[index]

        key_idx += 1

    return ciphertext
    


def vigenere_cipher_decrypt(ciphertext, key, alphabet):
    alphabet_len = len(alphabet)
    key_len = len(key)
    key_idx = 0
    
    plaintext = ""

    for char in ciphertext:
        if char not in alphabet:
            plaintext += char
            continue
        
        shift = alphabet.index(key[key_idx % key_len])
        
        index = (alphabet.index(char) - shift) % alphabet_len
        
        plaintext += alphabet[index]

        key_idx += 1

    return plaintext

