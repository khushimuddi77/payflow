
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Bank
from app.schemas.bank import BankCreate, BankResponse

router = APIRouter(prefix="/banks", tags=["Banks"])


@router.get("/", response_model=list[BankResponse])
def get_banks(db: Session = Depends(get_db)):
    return db.query(Bank).all()


@router.post("/", response_model=BankResponse, status_code=201)
def create_bank(
    bank_data: BankCreate,
    db: Session = Depends(get_db)
):
    existing_bank = db.query(Bank).filter(
        Bank.code == bank_data.code
    ).first()

    if existing_bank:
        raise HTTPException(
            status_code=409,
            detail="Bank code already exists"
        )

    bank = Bank(**bank_data.model_dump())

    db.add(bank)
    db.commit()
    db.refresh(bank)

    return bank
