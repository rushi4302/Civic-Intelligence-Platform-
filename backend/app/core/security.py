from passlib.context import CryptContext
import hashlib
from datetime import datetime, timedelta, timezone
from jose import jwt

from fastapi.security import HTTPBearer

security = HTTPBearer()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
)

from secrets import token_urlsafe
from datetime import datetime, timedelta


# Password Hashing
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    return pwd_context.verify(
        plain_password,
        hashed_password,
    )

# JWT Configuration
SECRET_KEY = "thisisanrushikeshjoshitokenkeytakeitas4302"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def create_access_token(data: dict) -> str:
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

def decode_access_token(token: str):
    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
    )

def generate_reset_token() -> str:
    return token_urlsafe(32)


def get_reset_token_expiry() -> datetime:
    return datetime.utcnow() + timedelta(minutes=30)



def hash_reset_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()



