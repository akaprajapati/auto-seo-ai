from app.db.session import SessionLocal
from app.models.user import User
from app.core.security import hash_password  # use your existing function

db = SessionLocal()

try:
    email = "admin@test.com"
    password = "12345678"

    existing = db.query(User).filter(User.email == email).first()

    if existing:
        print("❌ User already exists")
    else:
        user = User(
            email=email,
            password_hash=hash_password(password),
            is_active=True
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        print(f"✅ User created: {user.email}")

finally:
    db.close()