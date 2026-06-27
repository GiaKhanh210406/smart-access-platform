from app.core.database import SessionLocal
import app.models

from app.models.rbac import Permission

db = SessionLocal()

permissions = [
    ("lock.unlock", "Unlock Lock", "lock"),
    ("lock.view", "View Locks", "lock"),
    ("booking.create", "Create Booking", "pms"),
    ("booking.view", "View Booking", "pms"),
    ("attendance.view", "View Attendance", "attendance"),
]

for code, name, module in permissions:
    exists = db.query(Permission).filter_by(code=code).first()
    if not exists:
        db.add(Permission(code=code, name=name, module=module))

db.commit()
db.close()

print("Permissions seeded!")
