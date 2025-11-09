from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Item, Category, User, Location
from app.schemas import ItemCreate, ItemRead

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
@router.get("/", response_model=list[ItemRead])
def list_items(db: Session = Depends(get_db)):
    return db.query(Item).all()

# -----------------------
# READ ONE
# -----------------------
@router.get("/{item_id}", response_model=ItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return db_item

# -----------------------
# CREATE
# -----------------------
@router.post("/", response_model=ItemRead)
def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    # Validar que exista la categoría, owner y location
    category = db.query(Category).filter(Category.id == item.category_id).first()
    owner = db.query(User).filter(User.id == item.owner_id).first()
    location = db.query(Location).filter(Location.id == item.location_id).first()

    if not category:
        raise HTTPException(status_code=400, detail="Category not found")
    if not owner:
        raise HTTPException(status_code=400, detail="Owner not found")
    if not location:
        raise HTTPException(status_code=400, detail="Location not found")

    db_item = Item(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# -----------------------
# UPDATE
# -----------------------
@router.put("/{item_id}", response_model=ItemRead)
def update_item(item_id: int, item: ItemCreate, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    # Validar referencias
    category = db.query(Category).filter(Category.id == item.category_id).first()
    owner = db.query(User).filter(User.id == item.owner_id).first()
    location = db.query(Location).filter(Location.id == item.location_id).first()

    if not category:
        raise HTTPException(status_code=400, detail="Category not found")
    if not owner:
        raise HTTPException(status_code=400, detail="Owner not found")
    if not location:
        raise HTTPException(status_code=400, detail="Location not found")

    # Actualizar campos
    db_item.name = item.name
    db_item.description = item.description
    db_item.category_id = item.category_id
    db_item.owner_id = item.owner_id
    db_item.location_id = item.location_id
    db_item.points_cost = item.points_cost
    db_item.is_available = item.is_available

    db.commit()
    db.refresh(db_item)
    return db_item

# -----------------------
# DELETE
# -----------------------
@router.delete("/{item_id}", response_model=dict)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(db_item)
    db.commit()
    return {"message": f"Item {item_id} deleted"}
