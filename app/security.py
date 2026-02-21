import hashlib
import bcrypt


def hash_password(password: str) -> str:
    # Convert long password into fixed-length SHA256 (handles passwords > 72 bytes)
    password_hash = hashlib.sha256(password.encode()).hexdigest()
    # Hash with bcrypt
    salt = bcrypt.gensalt(rounds=12)
    hashed = bcrypt.hashpw(password_hash.encode(), salt)
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # Convert plain password to SHA256
    password_hash = hashlib.sha256(plain_password.encode()).hexdigest()
    # Verify with bcrypt
    return bcrypt.checkpw(password_hash.encode(), hashed_password.encode())