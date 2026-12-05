
from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base


class Customer(Base):

    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(15), unique=True, nullable=False)

    bank_id = Column(Integer, ForeignKey("banks.id"), nullable=False)

    status = Column(String(20), default="ACTIVE")
