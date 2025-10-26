from pydantic import BaseModel, EmailStr


class UserSchema(BaseModel):
    user_id: int
    name: str
    email: EmailStr

    class Config:
        orm_mode = True
