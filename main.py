from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, User, Task
import auth

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Auth APIs ---
@app.post("/register")
def register(user: dict, db: Session = Depends(get_db)):
    db_user = User(email=user['email'], password=auth.hash_pass(user['password']))
    db.add(db_user)
    db.commit()
    return {"message": "User created"}

@app.post("/login")
def login(user: dict, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user['email']).first()
    if not db_user or not auth.verify_pass(user['password'], db_user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")
    token = auth.create_token({"sub": db_user.email, "id": db_user.id})
    return {"access_token": token, "token_type": "bearer"}

# --- Task APIs ---
@app.get("/tasks")
def get_tasks(user_id: int, db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.owner_id == user_id).all()

@app.post("/tasks")
def create_task(task: dict, db: Session = Depends(get_db)):
    new_task = Task(**task)
    db.add(new_task)
    db.commit()
    return new_task

@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: dict, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    for key, value in updated_task.items():
        setattr(task, key, value)
    db.commit()
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    db.query(Task).filter(Task.id == task_id).delete()
    db.commit()
    return {"message": "Deleted"}
