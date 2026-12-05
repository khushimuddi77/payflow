
from sqlalchemy import Column, Integer, String, ForeignKey, Numeric
from app.database import Base


class Account(Base):

    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)

    account_number = Column(String(20), unique=True, nullable=False)

    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)

    account_type = Column(String(30), default="SAVINGS")

    balance = Column(Numeric(15, 2), default=0.00, nullable=False)

    currency = Column(String(3), default="INR")

    status = Column(String(20), default="ACTIVE")
