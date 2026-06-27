from app.core.database import SessionLocal
import app.models

from app.models.user import User
from app.core.permission_service import get_user_permissions

db = SessionLocal()

user = db.query(User).filter_by(email="admin@example.com").first()

permissions = get_user_permissions(user, db)

print("Admin permissions:")
for p in permissions:
    print(p)

db.close()
