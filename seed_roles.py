from app.core.database import SessionLocal
import app.models

from app.models.rbac import Role, Permission, RolePermission, UserRole
from app.models.user import User
from app.models.organization import Organization

db = SessionLocal()

# Lấy organization đầu tiên
org = db.query(Organization).first()

if not org:
    print("No organization found!")
    exit()

# Tạo role Admin nếu chưa có
role = db.query(Role).filter_by(name="Admin", organization_id=org.id).first()

if not role:
    role = Role(name="Admin", organization_id=org.id)
    db.add(role)
    db.commit()
    db.refresh(role)
    print("Admin role created")

# Gán tất cả permission cho role
permissions = db.query(Permission).all()

for p in permissions:
    exists = db.query(RolePermission).filter_by(
        role_id=role.id,
        permission_id=p.id
    ).first()

    if not exists:
        db.add(RolePermission(
            role_id=role.id,
            permission_id=p.id
        ))

db.commit()

# Gán role cho admin user
admin = db.query(User).filter_by(email="admin@example.com").first()

if admin:
    exists = db.query(UserRole).filter_by(
        user_id=admin.id,
        role_id=role.id
    ).first()

    if not exists:
        db.add(UserRole(user_id=admin.id, role_id=role.id))
        db.commit()
        print("Admin user linked to Admin role")

db.close()

print("Roles seeded successfully!")
