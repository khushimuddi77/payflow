
from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: str
    bank_id: int


class CustomerResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    bank_id: int
    status: str

    model_config = ConfigDict(from_attributes=True)
