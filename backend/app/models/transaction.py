
import uuid

from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    transaction_id = Column(
        String(36),
        unique=True,
        nullable=False,
        default=lambda: str(uuid.uuid4())
    )

    sender_account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )

    receiver_account_id = Column(
        Integer,
        ForeignKey("accounts.id"),
        nullable=False
    )

    amount = Column(Numeric(15, 2), nullable=False)
    currency = Column(String(3), default="INR")
    payment_method = Column(String(20), nullable=False)

    status = Column(String(20), default="PENDING")

    reference = Column(String(100), nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
