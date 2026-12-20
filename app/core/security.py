from pwdlib import PasswordHash


password_hash = PasswordHash.recommended()


def hash_password(plain_pwd: str) -> str:
    return password_hash.hash(plain_pwd)

def verify_password(plain_pwd: str, hashed_pwd: str) -> bool:
    return password_hash.verify(plain_pwd, hashed_pwd)