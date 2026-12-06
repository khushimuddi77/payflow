
from decimal import Decimal
from pydantic import BaseModel, ConfigDict


class AccountResponse(BaseModel):
    id: int
    account_number: str
    customer_id: int
    account_type: str
    balance: Decimal
    currency: str
    status: str

    model_config = ConfigDict(from_attributes=True)
