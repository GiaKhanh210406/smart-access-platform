from app.core.database import SessionLocal, engine, Base

# CHỈ import User, KHÔNG import app.models
from app.models.user import User
from app.core.security import get_password_hash

# QUAN TRỌNG: import models 1 lần DUY NHẤT sau cùng
import app.models

Base.metadata.create_all(bind=engine)

db = SessionLocal()

existing = db.query(User).filter(User.email == "admin@example.com").first()

if not existing:
    user = User(
        email="admin@example.com",
        hashed_password=get_password_hash("123456")
    )
    db.add(user)
    db.commit()
    print("User inserted!")
else:
    print("User already exists")

db.close()

