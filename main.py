from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models, schemas, crud
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@app.post("/users")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)


# GET ALL ACTIVE
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return crud.get_users(db)


# GET BY ID
@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user(db, user_id)


# UPDATE
@app.put("/users/{user_id}")
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.update_user(db, user_id, user)


# SOFT DELETE
@app.delete("/users/soft/{user_id}")
def soft_delete(user_id: int, db: Session = Depends(get_db)):
    return crud.soft_delete(db, user_id)


# HARD DELETE
@app.delete("/users/hard/{user_id}")
def hard_delete(user_id: int, db: Session = Depends(get_db)):
    return crud.hard_delete(db, user_id)


# GET DELETED USERS
@app.get("/users/deleted")
def deleted_users(db: Session = Depends(get_db)):
    return crud.get_deleted_users(db)


# RESTORE BY ID
@app.post("/users/restore/{user_id}")
def restore_user(user_id: int, db: Session = Depends(get_db)):
    return crud.restore_user(db, user_id)


# RESTORE ALL
@app.post("/users/restore-all")
def restore_all(db: Session = Depends(get_db)):
    return crud.restore_all(db)