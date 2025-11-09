from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import SessionLocal
from app.models import PointsTransaction, User
from app.schemas import PointsTransactionCreate, PointsTransactionRead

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
@router.get("/", response_model=list[PointsTransactionRead])
def list_points_transactions(db: Session = Depends(get_db)):
    return db.query(PointsTransaction).all()

# -----------------------
# READ ONE
# -----------------------
@router.get("/{pt_id}", response_model=PointsTransactionRead)
def get_points_transaction(pt_id: int, db: Session = Depends(get_db)):
    db_pt = db.query(PointsTransaction).filter(PointsTransaction.id == pt_id).first()
    if not db_pt:
        raise HTTPException(status_code=404, detail="PointsTransaction not found")
    return db_pt

# -----------------------
# CREATE
# -----------------------
@router.post("/", response_model=PointsTransactionRead)
def create_points_transaction(pt: PointsTransactionCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == pt.user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    db_pt = PointsTransaction(
        user_id=pt.user_id,
        change=pt.change,
        reason=pt.reason,
        created_at=datetime.utcnow()
    )
    user.points_balance += pt.change

    db.add(db_pt)
    db.commit()
    db.refresh(db_pt)
    return db_pt

# -----------------------
# UPDATE
# -----------------------
@router.put("/{pt_id}", response_model=PointsTransactionRead)
def update_points_transaction(pt_id: int, pt: PointsTransactionCreate, db: Session = Depends(get_db)):
    db_pt = db.query(PointsTransaction).filter(PointsTransaction.id == pt_id).first()
    if not db_pt:
        raise HTTPException(status_code=404, detail="PointsTransaction not found")

    user = db.query(User).filter(User.id == db_pt.user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    # Revertir balance anterior
    user.points_balance -= db_pt.change
    # Aplicar nuevo cambio
    db_pt.user_id = pt.user_id
    db_pt.change = pt.change
    db_pt.reason = pt.reason
    db_pt.created_at = datetime.utcnow()
    user.points_balance += pt.change

    db.commit()
    db.refresh(db_pt)
    return db_pt

# -----------------------
# DELETE
# -----------------------
@router.delete("/{pt_id}", response_model=dict)
def delete_points_transaction(pt_id: int, db: Session = Depends(get_db)):
    db_pt = db.query(PointsTransaction).filter(PointsTransaction.id == pt_id).first()
    if not db_pt:
        raise HTTPException(status_code=404, detail="PointsTransaction not found")

    user = db.query(User).filter(User.id == db_pt.user_id).first()
    if user:
        # Revertir balance
        user.points_balance -= db_pt.change

    db.delete(db_pt)
    db.commit()
    return {"message": f"PointsTransaction {pt_id} deleted and balance updated"}
