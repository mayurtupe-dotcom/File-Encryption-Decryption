# File Encryption & Decryption Tool

A beginner cybersecurity web app that protects files with a password.

**Live demo:** https://file-encryption-decryption.onrender.com

## Features
- Encrypt any file up to 10 MB
- Decrypt it with the same password
- Error message for a wrong password or changed file
- Activity history at `/history` (passwords are never stored)

## Technology
Python, Flask, Bootstrap, SQLite, Flask-SQLAlchemy, cryptography

## How it works
1. PBKDF2-HMAC-SHA256 turns the password and a random salt into a 256-bit key.
2. AES-256-GCM encrypts the file using a random nonce.
3. The output file stores salt, nonce and encrypted data.
4. GCM detects a wrong key or any change to the file.

## Run locally
```
cd File-Encryption-Decryption
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Limitations
- Educational project: use only test files on the live demo.
- History is visible to everyone and may reset on the free server.
- A forgotten password cannot be recovered.

## Future improvements
User login, private history and large file support.
