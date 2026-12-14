# File Encryption Tool

Encrypt any file with a password. Decrypt only with the correct password.

Task 4 - Cyber Security Internship.

## How It Works

- Password is never stored in code. User enters it securely.
- Random 16-byte salt is generated for each encryption.
- Key derived via PBKDF2HMAC (SHA-256, 600,000 iterations).
- File encrypted with Fernet (AES).
- Salt stored at start of file: `[Salt] + [Encrypted Data]`

## How to Run

```bash
pip install cryptography

# Encrypt
python file_encryptor.py encrypt sample.txt sample.enc

# Decrypt
python file_encryptor.py decrypt sample.enc sample_decrypted.txt

# Hash
python file_encryptor.py hash sample.txt
