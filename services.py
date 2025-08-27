from models import User
from sqlalchemy.orm import Session
from schemas import UserCreate


# Create User
def create_user(db: Session, user: UserCreate):
    user_instance = User(**user.model_dump())
    db.add(user_instance)
    db.commit()
    db.refresh(user_instance)
    return user_instance

# Get All User
def get_users(db: Session):
    return db.query(User).all()


# Get User By ID
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()

# Update User
def update_user(db: Session, user_id: int, user: UserCreate):
    user_queryset = db.query(User).filter(User.id == user_id)
    if user_queryset:
        for key, value in user.model_dump().items():
            setattr(user_queryset.first(), key, value)
        db.commit()
        db.refresh(user_queryset.first())
    return user_queryset.first()

# Delete User
def delete_user(db: Session, user_id: int):
    user_queryset = db.query(User).filter(User.id == id).first()
    if user_queryset:
        db.delete(user_queryset)
        db.commit()
    return user_queryset