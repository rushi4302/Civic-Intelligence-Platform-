from datetime import datetime
import asyncio

from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.core.roles import UserRole
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    generate_reset_token,
    get_reset_token_expiry,
    hash_reset_token,
)
from app.utils.email import send_reset_email


class UserService:

    @staticmethod
    def create_user(db: Session, user: UserCreate) -> User:

        existing_user = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if existing_user:
            raise ValueError("Email already registered")

        db_user = User(
            full_name=user.full_name,
            email=user.email,
            hashed_password=hash_password(user.password),
            role=UserRole.CITIZEN,
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        return db_user

    @staticmethod
    def login_user(db: Session, user: UserLogin):

        db_user = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if not db_user:
            raise ValueError("Invalid email or password")

        if not verify_password(
            user.password,
            db_user.hashed_password,
        ):
            raise ValueError("Invalid email or password")

        token = create_access_token(
            {
                "sub": str(db_user.id),
                "email": db_user.email,
                "role": db_user.role.value,
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer",
        }

    @staticmethod
    def forgot_password(email: str, db: Session):

        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        # Don't reveal whether the email exists
        if user is None:
            return {
                "message": "If an account exists, a password reset email has been sent."
            }

        token = generate_reset_token()

        # Store only the hash
        user.reset_token = hash_reset_token(token)
        user.reset_token_expiry = get_reset_token_expiry()

        db.commit()

        # Send the original token by email
        asyncio.run(
            send_reset_email(
                user.email,
                token,
            )
        )

        return {
            "message": "If an account exists, a password reset email has been sent."
        }

    @staticmethod
    def reset_password(token: str, new_password: str, db: Session):

        hashed_token = hash_reset_token(token)

        user = (
            db.query(User)
            .filter(User.reset_token == hashed_token)
            .first()
        )

        if user is None:
            raise ValueError("Invalid reset token.")

        if (
            user.reset_token_expiry is None
            or user.reset_token_expiry < datetime.utcnow()
        ):
            raise ValueError("Reset token has expired.")

        user.hashed_password = hash_password(new_password)

        user.reset_token = None
        user.reset_token_expiry = None

        db.commit()

        return {
            "message": "Password reset successfully."
        }