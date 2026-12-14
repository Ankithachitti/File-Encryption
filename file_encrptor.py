
import os
import hashlib
import argparse
import base64
from getpass import getpass
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT_SIZE = 16
ITERATIONS = 600000  # Task lo cheppinattu

def derive_key(password: str, salt: bytes):
    """Password + Salt -> Key using PBKDF2HMAC SHA-256"""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS,
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

def sha256_hash(filepath):
    h = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while True:
            chunk = f.read(8192)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()

def encrypt_file(input_file, output_file, password):
    salt = os.urandom(SALT_SIZE)  # Random 16-byte salt
    key = derive_key(password, salt)
    data = open(input_file, 'rb').read()
    encrypted = Fernet(key).encrypt(data)
    # Salt ni file START lo store chesthunnam
    open(output_file, 'wb').write(salt + encrypted)
    print(f"[SUCCESS] Encrypted: {input_file} -> {output_file}")

def decrypt_file(input_file, output_file, password):
    file_data = open(input_file, 'rb').read()
    salt = file_data[:SALT_SIZE]
    encrypted = file_data[SALT_SIZE:]
    key = derive_key(password, salt)
    try:
        decrypted = Fernet(key).decrypt(encrypted)
    except InvalidToken:
        print("[ERROR] Wrong Password! Decryption failed. No output file created.")
        if os.path.exists(output_file):
            os.remove(output_file)
        return False
    open(output_file, 'wb').write(decrypted)
    print(f"[SUCCESS] Decrypted: {input_file} -> {output_file}")
    return True

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="File Encryption Tool")
    parser.add_argument("command", choices=["encrypt", "decrypt", "hash"])
    parser.add_argument("input", help="Input file")
    parser.add_argument("output", nargs="?", help="Output file")
    args = parser.parse_args()

    if args.command == "hash":
        print(f"SHA-256 of {args.input}: {sha256_hash(args.input)}")
    else:
        # Password code lo ledu - user ni adugutham
        password = getpass("Enter Password: ")
        if args.command == "encrypt":
            encrypt_file(args.input, args.output, password)
        else:
            decrypt_file(args.input, args.output, password)