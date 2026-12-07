
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Account, Transaction
from app.schemas.transaction import TransactionCreate, TransactionResponse

router = APIRouter(prefix="/transactions", tags=["Transactions"])


# 1. Create a transaction
@router.post("/", response_model=TransactionResponse, status_code=201)
def create_transaction(
    payment: TransactionCreate,
    db: Session = Depends(get_db)
):
    if payment.sender_account_id == payment.receiver_account_id:
        raise HTTPException(
            status_code=400,
            detail="Sender and receiver accounts must be different"
        )

    try:
        accounts = (
            db.query(Account)
            .filter(
                Account.id.in_([
                    payment.sender_account_id,
                    payment.receiver_account_id
                ])
            )
            .order_by(Account.id)
            .with_for_update()
            .all()
        )

        account_map = {account.id: account for account in accounts}

        sender = account_map.get(payment.sender_account_id)
        receiver = account_map.get(payment.receiver_account_id)

        if not sender or not receiver:
            raise HTTPException(
                status_code=404,
                detail="Sender or receiver account not found"
            )

        if sender.status != "ACTIVE" or receiver.status != "ACTIVE":
            raise HTTPException(
                status_code=400,
                detail="Both accounts must be active"
            )

        if sender.currency != payment.currency or receiver.currency != payment.currency:
            raise HTTPException(
                status_code=400,
                detail="Account currency does not match payment currency"
            )

        if sender.balance < payment.amount:
            raise HTTPException(
                status_code=400,
                detail="Insufficient balance"
            )

        sender.balance -= payment.amount
        receiver.balance += payment.amount

        transaction = Transaction(
            sender_account_id=sender.id,
            receiver_account_id=receiver.id,
            amount=payment.amount,
            currency=payment.currency,
            payment_method=payment.payment_method,
            status="SUCCESS",
            reference=payment.reference
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Payment processing failed"
        )


# 2. Get all transactions
@router.get("/", response_model=list[TransactionResponse])
def get_transactions(db: Session = Depends(get_db)):
    return (
        db.query(Transaction)
        .order_by(Transaction.id.desc())
        .all()
    )


# 3. Get transaction by UUID
@router.get("/{transaction_id}", response_model=TransactionResponse)
def get_transaction(
    transaction_id: str,
    db: Session = Depends(get_db)
):
    transaction = (
        db.query(Transaction)
        .filter(Transaction.transaction_id == transaction_id)
        .first()
    )

    if not transaction:
        raise HTTPException(
            status_code=404,
            detail="Transaction not found"
        )

    return transaction
