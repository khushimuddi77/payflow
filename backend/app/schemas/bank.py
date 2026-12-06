
from pydantic import BaseModel, ConfigDict


class BankCreate(BaseModel):
    name: str
    code: str
    country: str = "India"


class BankResponse(BaseModel):
    id: int
    name: str
    code: str
    country: str
    status: str

    model_config = ConfigDict(from_attributes=True)
