# services/ — business logic

Nơi chứa **logic thật**: điều phối, tính toán, gọi DB/LLM. Router gọi xuống đây.
Tách khỏi FastAPI (không import Request/Response) ⇒ **dễ test** bằng unit test.

## Khuôn mẫu / Pattern
```python
# app/services/user_service.py
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import hash_password

def create_user(db: Session, email: str, password: str) -> User:
    user = User(email=email, password_hash=hash_password(password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
```

Router chỉ việc: `user = user_service.create_user(db, ...)` rồi trả schema.
