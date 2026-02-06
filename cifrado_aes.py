import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from getpass import getpass

SALT_SIZE = 16
IV_SIZE = 16
KEY_SIZE = 32
ITERATIONS = 100_000


def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode())


def encrypt_file():
    filename = input("Archivo a cifrar: ")
    password = getpass("Clave de cifrado: ")

    with open(filename, "rb") as f:
        data = f.read()

    salt = os.urandom(SALT_SIZE)
    iv = os.urandom(IV_SIZE)
    key = derive_key(password, salt)

    pad_len = 16 - (len(data) % 16)
    data += bytes([pad_len]) * pad_len

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(data) + encryptor.finalize()

    output_file = filename + ".aes"
    with open(output_file, "wb") as f:
        f.write(salt + iv + encrypted_data)

    print(f"✅ Archivo cifrado: {output_file}")


def decrypt_file():
    filename = input("Archivo a descifrar (.aes): ")
    password = getpass("Clave de descifrado: ")

    with open(filename, "rb") as f:
        salt = f.read(SALT_SIZE)
        iv = f.read(IV_SIZE)
        encrypted_data = f.read()

    key = derive_key(password, salt)

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    data = decryptor.update(encrypted_data) + decryptor.finalize()

    pad_len = data[-1]
    data = data[:-pad_len]

    output_file = filename.replace(".aes", ".dec")
    with open(output_file, "wb") as f:
        f.write(data)

    print(f"🔓 Archivo descifrado: {output_file}")


def main():
    print("\n=== CIFRADOR AES (Password) ===")
    print("1. Cifrar archivo")
    print("2. Descifrar archivo")

    option = input("Selecciona opción (1 o 2): ")

    if option == "1":
        encrypt_file()
    elif option == "2":
        decrypt_file()
    else:
        print("❌ Opción inválida")


if __name__ == "__main__":
    main()
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from getpass import getpass

SALT_SIZE = 16
IV_SIZE = 16
KEY_SIZE = 32
ITERATIONS = 100_000


def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_SIZE,
        salt=salt,
        iterations=ITERATIONS,
    )
    return kdf.derive(password.encode())


def encrypt_file():
    filename = input("Archivo a cifrar: ")
    password = getpass("Clave de cifrado: ")

    with open(filename, "rb") as f:
        data = f.read()

    salt = os.urandom(SALT_SIZE)
    iv = os.urandom(IV_SIZE)
    key = derive_key(password, salt)

    pad_len = 16 - (len(data) % 16)
    data += bytes([pad_len]) * pad_len

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    encrypted_data = encryptor.update(data) + encryptor.finalize()

    output_file = filename + ".aes"
    with open(output_file, "wb") as f:
        f.write(salt + iv + encrypted_data)

    print(f"✅ Archivo cifrado: {output_file}")


def decrypt_file():
    filename = input("Archivo a descifrar (.aes): ")
    password = getpass("Clave de descifrado: ")

    with open(filename, "rb") as f:
        salt = f.read(SALT_SIZE)
        iv = f.read(IV_SIZE)
        encrypted_data = f.read()

    key = derive_key(password, salt)

    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    data = decryptor.update(encrypted_data) + decryptor.finalize()

    pad_len = data[-1]
    data = data[:-pad_len]

    output_file = filename.replace(".aes", ".dec")
    with open(output_file, "wb") as f:
        f.write(data)

    print(f"🔓 Archivo descifrado: {output_file}")


def main():
    print("\n=== CIFRADOR AES (Password) ===")
    print("1. Cifrar archivo")
    print("2. Descifrar archivo")

    option = input("Selecciona opción (1 o 2): ")

    if option == "1":
        encrypt_file()
    elif option == "2":
        decrypt_file()
    else:
        print("❌ Opción inválida")


if __name__ == "__main__":
    main()
