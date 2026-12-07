
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from typing import Literal


class TransactionCreate(BaseModel):
    sender_account_id: int
    receiver_account_id: int
    amount: Decimal = Field(gt=0, max_digits=15, decimal_places=2)
    currency: Literal["INR"] = "INR"
    payment_method: Literal["UPI", "CARD", "BANK_TRANSFER"]
    reference: str | None = None


class TransactionResponse(BaseModel):
    id: int
    transaction_id: str
    sender_account_id: int
    receiver_account_id: int
    amount: Decimal
    currency: str
    payment_method: str
    status: str
    reference: str | None
    model_config = ConfigDict(from_attributes=True)
