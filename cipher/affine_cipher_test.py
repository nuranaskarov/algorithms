from test import Test
from cipher.affine_cipher import affine_cipher_encrypt, affine_cipher_decrypt
from string import ascii_lowercase


@Test
def affine_cipher_test_encrypt(ctx):
    given = ["nuran askarov", 5, 8, ascii_lowercase]
    expected = "vepiv iugipaj"
    print(ascii_lowercase)
    

    actual = affine_cipher_encrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def affine_cipher_test_decrypt(ctx):
    given = ["vepiv iugipaj", 5, 8, ascii_lowercase]
    expected = "nuran askarov"

    actual = affine_cipher_decrypt(*given)

    ctx.assertEqual(actual, expected)


@Test
def affine_cipher_test_encrypt_and_decrypt(ctx):
    plaintext = "salam, dostlar!"
    a = 11
    b = 12
    alphabet = ascii_lowercase

    encrypted = affine_cipher_encrypt(plaintext, a, b, alphabet)
    decrypted = affine_cipher_decrypt(encrypted, a, b, alphabet)

    ctx.assertEqual(decrypted, plaintext)


@Test
def affine_cipher_test_invalid_a_throws_error(ctx):
    given = ["salam, dostlar!", 13, 12, ascii_lowercase]

    ctx.assertRaises(ValueError, lambda: affine_cipher_encrypt(*given))
