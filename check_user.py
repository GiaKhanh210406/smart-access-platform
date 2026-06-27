from app.core.database import SessionLocal
import app.models  # <-- QUAN TRỌNG (load toàn bộ models)
from app.models.user import User

db = SessionLocal()

user = db.query(User).filter(User.email == "admin@example.com").first()

print(user)

db.close()
