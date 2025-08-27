from fastapi import FastAPI, Depends, HTTPException
import services, models, schemas
from database import get_db, engine
from sqlalchemy.orm import Session

app = FastAPI()

# Get all users
@app.get("/users/", response_model=list[schemas.User])
def get_all_users(db: Session = Depends(get_db)):
    return services.get_users(db)


# Get a user by ID
@app.get("/users/{user_id}", response_model=schemas.User)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user_queryset = services.get_user(db, user_id)
    if user_queryset:
        return user_queryset
    raise HTTPException(status_code=404, detail="User not found")


# Create a new user
@app.post("/users/", response_model=schemas.User)
def create_new_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return services.create_user(db, user)

# Update User
@app.put("/users/{user_id}", response_model=schemas.User)
def update_user(user_id: int, user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_update = services.update_user(db, user_id, user)
    if not db_update:
        raise HTTPException(status_code=404, detail="User not found")
    return db_update


# Delete User
@app.delete("/users/{id}", response_model=schemas.User)
def delete_user(id: int, db: Session = Depends(get_db)):
    delete_entry = services.delete_user(db, id)
    if delete_entry:
        return delete_entry
    raise HTTPException(status_code=404, detail="User not found")