
from sqlalchemy import Column, Integer, String
from app.database import Base


class Bank(Base):

    __tablename__ = "banks"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    code = Column(String(20), unique=True, nullable=False)

    country = Column(String(50), default="India")

    status = Column(String(20), default="ACTIVE")
