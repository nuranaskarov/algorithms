from test import Test
from cipher.xor_cipher import xor_cipher_encrypt, xor_cipher_decrypt
from string import ascii_lowercase


@Test
def xor_cipher_test_encrypt(ctx):
    given = ["nuran askarov", "XOR"]
    expected = "6: 9!r9<99==."

    actual = xor_cipher_encrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def xor_cipher_test_decrypt(ctx):
    given = ["6: 9!r9<99==.", "XOR"]
    expected = "nuran askarov"

    actual = xor_cipher_decrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def xor_cipher_test_encrypt_and_decrypt(ctx):
    plaintext = "salam, dostlar!"
    key = "hi"

    encrypted = xor_cipher_encrypt(plaintext, key)
    decrypted = xor_cipher_decrypt(encrypted, key)

    ctx.assertEqual(decrypted, plaintext)
