from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import SessionLocal
from app.models import Loan, Item, User
from app.schemas import LoanCreate, LoanRead

router = APIRouter()

# Dependencia para la sesión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -----------------------
# READ ALL
# -----------------------
@router.get("/", response_model=list[LoanRead])
def list_loans(db: Session = Depends(get_db)):
    return db.query(Loan).all()

# -----------------------
# READ ONE
# -----------------------
@router.get("/{loan_id}", response_model=LoanRead)
def get_loan(loan_id: int, db: Session = Depends(get_db)):
    db_loan = db.query(Loan).filter(Loan.id == loan_id).first()
    if not db_loan:
        raise HTTPException(status_code=404, detail="Loan not found")
    return db_loan

# -----------------------
# CREATE
# -----------------------
@router.post("/", response_model=LoanRead)
def create_loan(loan: LoanCreate, db: Session = Depends(get_db)):
    item = db.query(Item).filter(Item.id == loan.item_id).first()
    borrower = db.query(User).filter(User.id == loan.borrower_id).first()

    if not item:
        raise HTTPException(status_code=400, detail="Item not found")
    if not borrower:
        raise HTTPException(status_code=400, detail="Borrower not found")
    if not item.is_available:
        raise HTTPException(status_code=400, detail="Item not available")

    # Crear loan
    db_loan = Loan(
        item_id=loan.item_id,
        borrower_id=loan.borrower_id,
        start_date=loan.start_date or datetime.utcnow(),
        status="active"
    )
    item.is_available = False
    db.add(db_loan)
    db.commit()
    db.refresh(db_loan)
    return db_loan

# -----------------------
# UPDATE
# -----------------------
@router.put("/{loan_id}", response_model=LoanRead)
def update_loan(loan_id: int, loan: LoanCreate, db: Session = Depends(get_db)):
    db_loan = db.query(Loan).filter(Loan.id == loan_id).first()
    if not db_loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    item = db.query(Item).filter(Item.id == loan.item_id).first()
    borrower = db.query(User).filter(User.id == loan.borrower_id).first()
    if not item or not borrower:
        raise HTTPException(status_code=400, detail="Item or borrower not found")

    # Actualizar loan
    db_loan.item_id = loan.item_id
    db_loan.borrower_id = loan.borrower_id
    db_loan.start_date = loan.start_date or db_loan.start_date
    db.commit()
    db.refresh(db_loan)
    return db_loan

# -----------------------
# RETURN / DELETE
# -----------------------
@router.delete("/{loan_id}", response_model=dict)
def delete_loan(loan_id: int, db: Session = Depends(get_db)):
    db_loan = db.query(Loan).filter(Loan.id == loan_id).first()
    if not db_loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    # Marcar item como disponible si estaba activo
    item = db.query(Item).filter(Item.id == db_loan.item_id).first()
    if item:
        item.is_available = True

    db.delete(db_loan)
    db.commit()
    return {"message": f"Loan {loan_id} deleted / item returned"}
