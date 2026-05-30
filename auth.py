from jose import JWTError, jwt
import hashlib
from datetime import datetime, timedelta

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"

def hash_pass(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_pass(plain, hashed):
    return hashlib.sha256(plain.encode()).hexdigest() == hashed

def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=60)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
