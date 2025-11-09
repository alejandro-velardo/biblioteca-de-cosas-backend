from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, Float, DateTime
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

# -----------------------
# Usuarios
# -----------------------
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    role = Column(String, default="user")
    points_balance = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship("Item", back_populates="owner")
    loans = relationship("Loan", back_populates="borrower")
    points_transactions = relationship("PointsTransaction", back_populates="user")


# -----------------------
# Categorías de items
# -----------------------
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)

    items = relationship("Item", back_populates="category")


# -----------------------
# Ubicación de items
# -----------------------
class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True)
    name = Column(String)           # Ej: "Almacén principal"
    address = Column(String)        # Dirección completa
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)

    items = relationship("Item", back_populates="location")


# -----------------------
# Items
# -----------------------
class Item(Base):
    __tablename__ = "items"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    location_id = Column(Integer, ForeignKey("locations.id"))
    is_available = Column(Boolean, default=True)
    points_cost = Column(Integer, default=0)

    owner = relationship("User", back_populates="items")
    category = relationship("Category", back_populates="items")
    location = relationship("Location", back_populates="items")
    loans = relationship("Loan", back_populates="item")


# -----------------------
# Préstamos
# -----------------------
class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True)
    item_id = Column(Integer, ForeignKey("items.id"), nullable=False)
    borrower_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime)
    status = Column(String, default="active")  # active, returned, etc.

    item = relationship("Item", back_populates="loans")
    borrower = relationship("User", back_populates="loans")


# -----------------------
# Transacciones de puntos
# -----------------------
class PointsTransaction(Base):
    __tablename__ = "points_transactions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    change = Column(Integer, nullable=False)  # positivo o negativo
    reason = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="points_transactions")
