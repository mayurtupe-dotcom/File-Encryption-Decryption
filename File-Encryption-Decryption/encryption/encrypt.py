import os
from hashlib import pbkdf2_hmac
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def make_key(password, salt):
    return pbkdf2_hmac("sha256", password.encode(), salt, 600_000)

def encrypt_file(input_path, output_path, password):
    with open(input_path, "rb") as f:
        data = f.read()
    salt, nonce = os.urandom(16), os.urandom(12)
    encrypted = AESGCM(make_key(password, salt)).encrypt(nonce, data, None)
    with open(output_path, "wb") as f:
        f.write(salt + nonce + encrypted)