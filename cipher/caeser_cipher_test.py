from test import Test
from cipher.caeser_cipher import caeser_cipher_encrypt, caeser_cipher_decrypt
from string import ascii_lowercase


@Test
def caeser_cipher_test_encrypt(ctx):
    given = ["nuran askarov", 15, ascii_lowercase]
    expected = "cjgpc phzpgdk"

    actual = caeser_cipher_encrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def caeser_cipher_test_decrypt(ctx):
    given = ["cjgpc phzpgdk", 15, ascii_lowercase]
    expected = "nuran askarov"

    actual = caeser_cipher_decrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def caeser_cipher_test_encrypt_and_decrypt(ctx):
    plaintext = "salam, dostlar!"
    shift = 15
    alphabet = ascii_lowercase

    encrypted = caeser_cipher_encrypt(plaintext, shift, alphabet)
    decrypted = caeser_cipher_decrypt(encrypted, shift, alphabet)

    ctx.assertEqual(decrypted, plaintext)
