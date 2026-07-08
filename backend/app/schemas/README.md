# schemas/ — hợp đồng dữ liệu API (Pydantic)

Định nghĩa dữ liệu **vào/ra** của API. Tách khỏi model DB để: ẩn field nhạy cảm
(vd `password_hash`), đổi DB không lộ ra ngoài, validate input chặt.

## Khuôn mẫu / Pattern
```python
# app/schemas/user.py
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):        # input khi tạo
    email: EmailStr
    password: str

class UserOut(BaseModel):           # output trả về (KHÔNG có password)
    id: int
    email: EmailStr
    model_config = {"from_attributes": True}   # cho phép tạo từ ORM object
```

Quy ước tên: `XxxCreate` (input tạo), `XxxUpdate` (input sửa), `XxxOut` (output).
