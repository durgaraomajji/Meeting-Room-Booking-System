from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user_schema import UserCreate
from app.auth.hashing import hash_password


def get_user_by_username(db: Session, username: str):
    """
    Get a user by username.
    """
    return db.query(User).filter(User.username == username).first()


def get_user_by_id(db: Session, user_id: int):
    """
    Get a user by ID.
    """
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user: UserCreate):
    """
    Register a new user.
    """
    db_user = User(
        username=user.username,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


def authenticate_user(db: Session, username: str):
    """
    Return user by username.
    Password verification is handled in auth_routes.py.
    """
    return get_user_by_username(db, username)


def get_all_users(db: Session):
    """
    Get all users.
    """
    return db.query(User).all()


def delete_user(db: Session, user_id: int):
    """
    Delete a user.
    """
    user = get_user_by_id(db, user_id)

    if not user:
        return None

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}