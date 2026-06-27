from app.services.ttlock_service import get_lock_records, save_records

data = get_lock_records(6187477)

save_records(data["list"])

print("Saved to database")