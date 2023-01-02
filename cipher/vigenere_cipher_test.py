from test import Test
from cipher.vigenere_cipher import vigenere_cipher_encrypt, vigenere_cipher_decrypt
from string import ascii_lowercase


@Test
def vigenere_cipher_test_encrypt(ctx):
    given = ["nuran askarov", "softwareengineer", ascii_lowercase]
    expected = "fiwtj ajoeeud"

    actual = vigenere_cipher_encrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def vigenere_cipher_test_decrypt(ctx):
    given = ["fiwtj ajoeeud", "softwareengineer", ascii_lowercase]
    expected = "nuran askarov"

    actual = vigenere_cipher_decrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def vigenere_cipher_test_encrypt_and_decrypt(ctx):
    plaintext = "salam, dostlar!"
    key = "hellofriends"
    alphabet = ascii_lowercase

    encrypted = vigenere_cipher_encrypt(plaintext, key, alphabet)
    decrypted = vigenere_cipher_decrypt(encrypted, key, alphabet)

    ctx.assertEqual(decrypted, plaintext)
