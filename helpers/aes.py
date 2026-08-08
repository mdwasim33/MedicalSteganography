"""
AES-128 encryption/decryption utilities
"""
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad


def generate_aes_key() -> bytes:
    """Generate random 128-bit AES key."""
    return get_random_bytes(16)


def generate_aes_iv() -> bytes:
    """Generate random AES IV (16 bytes)."""
    return get_random_bytes(16)


def encrypt_aes_cbc(plaintext, key: bytes, iv: bytes = None) -> tuple:
    """
    Encrypt plaintext using AES-128 CBC mode.

    Parameters:
        plaintext (str or bytes): Data to encrypt
        key (bytes): 16-byte AES key
        iv (bytes): Optional 16-byte IV (generated if not provided)

    Returns:
        tuple: (ciphertext, iv)
    """
    if isinstance(plaintext, str):
        plaintext = plaintext.encode('utf-8')

    if iv is None:
        iv = generate_aes_iv()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))

    return ciphertext, iv


def decrypt_aes_cbc(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    """
    Decrypt ciphertext using AES-128 CBC mode.

    Parameters:
        ciphertext (bytes): Data to decrypt
        key (bytes): 16-byte AES key
        iv (bytes): 16-byte IV

    Returns:
        bytes: Decrypted plaintext
    """
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)
    return unpad(plaintext, AES.block_size)


def decrypt_aes_cbc_utf8(ciphertext: bytes, key: bytes, iv: bytes) -> str:
    """Decrypt and decode as UTF-8 string."""
    plaintext = decrypt_aes_cbc(ciphertext, key, iv)
    return plaintext.decode('utf-8')
