from sqlalchemy.orm import Session
from models import User
from datetime import datetime

# CREATE
def create_user(db: Session, data):
    user = User(name=data.name, email=data.email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# GET ALL ACTIVE USERS
def get_users(db: Session):
    return db.query(User).filter(User.is_deleted == False).all()


# GET BY ID
def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


# UPDATE
def update_user(db: Session, user_id: int, data):
    user = get_user(db, user_id)
    if user:
        user.name = data.name
        user.email = data.email
        db.commit()
    return user


# SOFT DELETE
def soft_delete(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        user.is_deleted = True
        user.deleted_at = datetime.utcnow()
        db.commit()
    return user


# HARD DELETE
def hard_delete(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        db.delete(user)
        db.commit()
    return user


# GET SOFT DELETED USERS
def get_deleted_users(db: Session):
    return db.query(User).filter(User.is_deleted == True).all()


# RESTORE BY ID
def restore_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if user:
        user.is_deleted = False
        user.deleted_at = None
        db.commit()
    return user


# RESTORE ALL
def restore_all(db: Session):
    users = db.query(User).filter(User.is_deleted == True).all()
    for user in users:
        user.is_deleted = False
        user.deleted_at = None
    db.commit()
    return users