from app.core.database import SessionLocal
import app.models
from app.models.rbac import Permission, Role, RolePermission, UserRole

db = SessionLocal()

print("\nPermissions:")
for p in db.query(Permission).all():
    print(p.id, p.code, p.module)

print("\nRoles:")
for r in db.query(Role).all():
    print(r.id, r.name, r.organization_id)

print("\nRolePermissions:")
for rp in db.query(RolePermission).all():
    print(rp.role_id, "->", rp.permission_id)

print("\nUserRoles:")
for ur in db.query(UserRole).all():
    print(ur.user_id, "->", ur.role_id)

db.close()
