from sqlalchemy import (
    Column,
    Integer,
    String,
)


from models.declarative_base import Base


class UserModel(Base):
    __tablename__ = "user"

    user_id = Column(Integer, primary_key=True)
    name = Column(String(50))
    email = Column(String(50))
