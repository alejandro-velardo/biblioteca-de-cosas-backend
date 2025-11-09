from datetime import datetime, timedelta
from random import randint, choice, uniform
from faker import Faker
from app.database import SessionLocal
from app.models import User, Category, Location, Item, Loan, PointsTransaction

fake = Faker()

db = SessionLocal()

# -----------------------
# Users (50)
# -----------------------
users = []
for _ in range(50):
    user = User(
        name=fake.name(),
        email=fake.unique.email(),
        password_hash="hashed_password",
        points_balance=randint(0, 100)
    )
    db.add(user)
    users.append(user)

db.commit()

# -----------------------
# Categories (5)
# -----------------------
category_names = ["Books", "Tools", "Electronics", "Games", "Kitchen"]
categories = []
for name in category_names:
    cat = Category(name=name, description=fake.sentence())
    db.add(cat)
    categories.append(cat)

db.commit()

# -----------------------
# Locations (5 random locations in Barcelona)
# -----------------------
# Approximate Barcelona lat/lon range
# Latitude: 41.3200 - 41.4500
# Longitude: 2.1000 - 2.2200
locations = []
for i in range(5):
    loc = Location(
        name=f"Warehouse {i+1}",
        address=fake.address(),
        latitude=uniform(41.3200, 41.4500),
        longitude=uniform(2.1000, 2.2200)
    )
    db.add(loc)
    locations.append(loc)

db.commit()

# -----------------------
# Items (100)
# -----------------------
items = []
for _ in range(100):
    item = Item(
        name=fake.word().capitalize(),
        description=fake.sentence(),
        category_id=choice(categories).id,
        owner_id=choice(users).id,
        location_id=choice(locations).id,
        is_available=choice([True, True, False]),  # más probabilidad de estar disponible
        points_cost=randint(1, 20)
    )
    db.add(item)
    items.append(item)

db.commit()

# -----------------------
# Loans (50)
# -----------------------
loans = []
for _ in range(50):
    item = choice(items)
    borrower = choice(users)
    start_date = datetime.utcnow() - timedelta(days=randint(1, 30))
    end_date = start_date + timedelta(days=randint(1, 14))
    status = choice(["active", "returned"])
    loan = Loan(
        item_id=item.id,
        borrower_id=borrower.id,
        start_date=start_date,
        end_date=end_date if status=="returned" else None,
        status=status
    )
    db.add(loan)
    loans.append(loan)

db.commit()

# -----------------------
# Points Transactions (100 random)
# -----------------------
for _ in range(100):
    pt = PointsTransaction(
        user_id=choice(users).id,
        change=randint(-10, 20),
        reason=fake.sentence(),
        created_at=datetime.utcnow() - timedelta(days=randint(0, 30))
    )
    db.add(pt)

db.commit()

print("✅ Large dataset inserted with Barcelona locations!")

db.close()
