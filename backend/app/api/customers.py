
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Customer, Bank
from app.schemas.customer import CustomerCreate, CustomerResponse

router = APIRouter(prefix="/customers", tags=["Customers"])


@router.get("/", response_model=list[CustomerResponse])
def get_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()


@router.post("/", response_model=CustomerResponse, status_code=201)
def create_customer(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db)
):
    # Check whether bank exists
    bank = db.query(Bank).filter(
        Bank.id == customer_data.bank_id
    ).first()

    if not bank:
        raise HTTPException(
            status_code=404,
            detail="Bank not found"
        )

    # Check duplicate email
    existing_email = db.query(Customer).filter(
        Customer.email == customer_data.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    # Check duplicate phone
    existing_phone = db.query(Customer).filter(
        Customer.phone == customer_data.phone
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="Phone number already registered"
        )

    customer = Customer(**customer_data.model_dump())

    db.add(customer)
    db.commit()
    db.refresh(customer)

    return customer
