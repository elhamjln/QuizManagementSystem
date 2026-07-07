from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

# این کلاس پایه است که ویژگی‌های مشترک را در آن قرار می‌دهیم
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

# این مدل برای زمانی است که کاربر می‌خواهد ثبت‌نام کند (ورودی)
class UserCreate(UserBase):
    password: str  # در اینجا پسورد خام را می‌گیریم

# این مدل برای زمانی است که ما اطلاعات را به کاربر نشان می‌دهیم (خروجی)
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        # این خط بسیار مهم است! اجازه می‌دهد Pydantic داده‌ها را مستقیماً 
        # از مدل‌های SQLAlchemy (که در مرحله قبل ساختیم) بخواند.
        from_attributes = True
