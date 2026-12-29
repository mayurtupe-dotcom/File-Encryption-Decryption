from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from encryption.encrypt import make_key

def decrypt_file(input_path, output_path, password):
    with open(input_path, "rb") as f:
        blob = f.read()
    salt, nonce, encrypted = blob[:16], blob[16:28], blob[28:]
    data = AESGCM(make_key(password, salt)).decrypt(nonce, encrypted, None)
    with open(output_path, "wb") as f:
        f.write(data)